"""Text to speech with word timings.

Live: ElevenLabs `/v1/text-to-speech/{voice}/with-timestamps`, which returns the
audio plus character-level timing. We convert that to word timings so captions
follow the real voice exactly.
Dry-run: a tone track with synthetic timings (clearly not speech).
"""
from __future__ import annotations

import base64
import time
import wave
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import requests

from ..render.captions import Word, words_from_char_alignment

API = "https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps"


@dataclass
class Speech:
    audio: Path
    words: list[Word]
    duration: float
    usd: float
    chars: int


class TTSError(RuntimeError):
    pass


class ElevenLabsTTS:
    def __init__(self, api_key: str, voice_id: str, model_id: str, usd_per_1k_chars: float):
        self.key, self.voice, self.model, self.rate = api_key, voice_id, model_id, usd_per_1k_chars

    def speak(self, text: str, out: Path, retries: int = 3) -> Speech:
        body = {"text": text, "model_id": self.model}
        headers = {"xi-api-key": self.key, "content-type": "application/json"}
        for attempt in range(retries):
            r = requests.post(API.format(voice=self.voice), params={"output_format": "mp3_44100_128"},
                              json=body, headers=headers, timeout=180)
            if r.status_code in (429, 500, 502, 503):
                time.sleep(5 * (2 ** attempt))
                continue
            if r.status_code in (400, 404) and "voice" in r.text.lower() and not getattr(self, "_added", False):
                self._added = True          # a Voice Library voice must be in the account first (18 Nov 2026: Mark)
                if self._add_shared():
                    continue
            if r.status_code != 200:
                raise TTSError(f"ElevenLabs {r.status_code}: {r.text[:300]}")
            j = r.json()
            out.write_bytes(base64.b64decode(j["audio_base64"]))
            al = j.get("alignment") or j.get("normalized_alignment")
            if not al:
                raise TTSError("ElevenLabs returned no alignment data")
            words = words_from_char_alignment(al["characters"], al["character_start_times_seconds"],
                                              al["character_end_times_seconds"])
            dur = words[-1].end if words else 0.0
            # ElevenLabs reports the characters it billed in a response header; fall back to the text length
            billed = r.headers.get("character-cost") or r.headers.get("x-character-count")
            self.last_meta = ({"chars_billed": int(billed), "source": "api"} if str(billed or "").isdigit()
                              else {"chars_sent": len(text), "source": "text_length"})
            chars = int(billed) if str(billed or "").isdigit() else len(text)
            return Speech(out, words, dur, chars / 1000 * self.rate, chars)
        raise TTSError("ElevenLabs kept failing")


def _shared_lookup(key: str, voice_id: str) -> dict | None:
    for q in ({"voice_id": voice_id}, {}):
        try:
            r = requests.get("https://api.elevenlabs.io/v1/shared-voices", headers={"xi-api-key": key},
                             params={"page_size": 100, **q}, timeout=30)
        except requests.RequestException:
            return None
        for v in (r.json().get("voices") or []) if r.ok else []:
            if v.get("voice_id") == voice_id:
                return v
    return None


def _add_shared_voice(key: str, voice_id: str) -> bool:
    v = _shared_lookup(key, voice_id)
    if not v or not v.get("public_owner_id"):
        return False
    r = requests.post(f"https://api.elevenlabs.io/v1/voices/add/{v['public_owner_id']}/{voice_id}",
                      headers={"xi-api-key": key}, json={"new_name": v.get("name") or voice_id}, timeout=30)
    return r.ok


ElevenLabsTTS._add_shared = lambda self: _add_shared_voice(self.key, self.voice)


class FakeTTS:
    SR = 48000

    def speak(self, text: str, out: Path) -> Speech:
        words, t = [], 0.12
        import re as _re
        for w in _re.sub(r"\[[^\]]*\]", " ", text).split():   # like ElevenLabs' alignment: tags are not words
            d = 0.16 + 0.045 * len(w)
            words.append(Word(w, t, t + d))
            t += d + 0.06 + (0.22 if w[-1:] in ".?!," else 0)
        total = t + 0.2
        a = np.zeros(int(total * self.SR))
        for w in words:
            s, e = int(w.start * self.SR), int(w.end * self.SR)
            n = e - s
            env = np.sin(np.pi * np.arange(n) / max(n, 1))
            a[s:e] += 0.3 * env * np.sin(2 * np.pi * (170 + 15 * len(w.text)) * np.arange(n) / self.SR)
        out = out.with_suffix(".wav")
        with wave.open(str(out), "wb") as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(self.SR)
            f.writeframes((np.clip(a, -1, 1) * 32767).astype("<i2").tobytes())
        return Speech(out, words, words[-1].end, 0.0, len(text))


# ---------------- credits (owner, 31 Oct 2026: the daily video stopped mid-way when credits ran out) ----------------

WARN_CREDITS = 20000     # roughly a week of videos (voice + music + sound effects); tell the owner in time to top up
MIN_CREDITS = 3000       # below this a video cannot finish: don't start one (nothing else gets paid for)


def credits_left(api_key: str) -> dict | None:
    """-> {"left", "limit", "resets"} or None if the key can't read the subscription (needs user_read)."""
    try:
        r = requests.get("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": api_key}, timeout=30)
        if r.status_code != 200:
            return None
        j = r.json()
        limit, used = int(j.get("character_limit") or 0), int(j.get("character_count") or 0)
        reset = j.get("next_character_count_reset_unix")
        return {"left": limit - used, "limit": limit,
                "resets": time.strftime("%d %b", time.gmtime(int(reset))) if reset else "?"}
    except Exception:  # noqa: BLE001
        return None


def credit_check(state, api_key: str) -> dict:
    """Warn the owner (once a day) when ElevenLabs credits run low. -> {"ok": bool, ...}."""
    from .. import notify
    c = credits_left(api_key)
    if c is None:
        return {"ok": True, "unknown": True}
    c["ok"] = c["left"] >= MIN_CREDITS
    if c["left"] < WARN_CREDITS:
        day = time.strftime("%Y-%m-%d", time.gmtime(time.time() + 5.5 * 3600))
        if state.get_setting("el_credit_warned") != day:
            state.set_setting("el_credit_warned", day)
            notify.send(state, f"⚠️ ElevenLabs credits are low: {c['left']:,} of {c['limit']:,} left (resets {c['resets']}). "
                               + ("That is not enough for a video: today's video is on hold until you top up."
                                  if not c["ok"] else "That's about a week of videos or less. Please top up soon."))
    return c
