"""Long-form GTA 6 videos (owner, 29 Nov 2026: "go ahead with now creating and uploading long form videos").

Plan: the "Long-Form Video Strategy" doc (12-16 min, chapters, the same Mark voice, official Rockstar footage,
$0 new spending). A long video is written by Claude in session as `config/longform/<id>.json`:

    {"id": "lucia-file", "title": "...", "description": "...", "tags": [...], "publish_at": "2026-...Z",
     "music": "series_epic_tech", "thumbnail": {"shot": "<shot id>", "f": 0.5, "x": 0.5, "lines": ["...", "..."]},
     "chapters": [{"title": null | "Chapter title", "beats": [["spoken line", "<shot id>", "CALLOUT" | null], ...]}],
     "sources": ["https://...", ...]}

Chapter 0 with "title": null is the cold open (no card). Each chapter is voiced in one go (natural flow, word
timings); the beats are timed from those word timings, each beat shows its shot (16:9, letterboxed like the
trailers), with a chapter card, callouts and the small GTA VI logo as overlays, music under the voice.
Voice per chapter is cached by text, so a fix re-voices only the chapter that changed.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from . import official_clips as oc
from .render import assemble as A
from .render import logo as L

ROOT = Path(__file__).resolve().parents[1]
SPECS = ROOT / "config" / "longform"
FONTS = ROOT / "assets" / "fonts"
W, H, FPS = 1920, 1080, 30
GAP = 0.55                     # pause after each chapter (s)
BADGE = "GTA 6"


def _font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), size)


def load(spec_id: str) -> dict:
    return json.loads((SPECS / f"{spec_id}.json").read_text())


def words_count(text: str) -> int:
    return len(text.split())


def _fact_segment(prev: Path | None, text: str, dur: float, out: Path) -> Path:
    """A FACT beat for a long video: the previous beat's footage keeps moving behind, blurred and darkened, with the
    fact in big words on top (1 Dec 2026: a still card for every missing picture felt like a slideshow)."""
    from .render.beats import fact_layer
    from .render.compose import Palette
    pal = Palette.from_cfg({"paper": "#FFFFFF", "ink": "#1F3BFF", "accent": "#1F3BFF", "highlight": "#FFD6E0"})
    png = out.with_suffix(".png")
    fact_layer((W, H), text, pal).save(png)
    if prev and prev.exists():
        src = ["-stream_loop", "-1", "-i", str(prev)]
        bg = f"[0:v]scale={W}:{H},setpts=PTS*1.6,boxblur=28:2,eq=brightness=-0.22:saturation=0.8[b]"
    else:
        src = ["-f", "lavfi", "-i", f"color=c=0x0c0e28:s={W}x{H}:r=30"]
        bg = "[0:v]null[b]"
    A.run(["ffmpeg", "-y", "-loglevel", "error", *src, "-loop", "1", "-i", str(png), "-t", f"{dur:.3f}",
           "-filter_complex", f"{bg};[b][1:v]overlay=0:0,fps=30,format=yuv420p", "-an", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", str(out)])
    return out


def check(spec: dict, shots: dict | None = None) -> list[str]:
    """Problems that must be fixed before any money is spent (empty = OK)."""
    shots = shots if shots is not None else oc.shots_catalogue()
    errs = []
    if not spec.get("title") or len(spec["title"]) > 100:
        errs.append("title missing or over 100 characters")
    chs = spec.get("chapters") or []
    if len(chs) < 4:
        errs.append("need a cold open + at least 3 chapters (YouTube chapters need 3)")
    prev = None
    total = 0
    for ci, ch in enumerate(chs):
        if ci > 0 and not ch.get("title"):
            errs.append(f"chapter {ci} has no title")
        for bi, b in enumerate(ch.get("beats") or []):
            text, shot = b[0], b[1]
            total += words_count(text)
            if shot == "FACT":
                ls_ = [x for x in str(b[2] if len(b) > 2 else "").split("|") if x.strip()]
                if not 1 <= len(ls_) <= 3 or any(len(x.strip()) > 26 for x in ls_):
                    errs.append(f"ch{ci} b{bi}: FACT needs 1-3 lines of at most 26 characters in the callout")
                prev = shot
                continue
            if shot not in shots:
                errs.append(f"ch{ci} b{bi}: unknown shot {shot}")
            elif shots[shot].get("avoid"):
                errs.append(f"ch{ci} b{bi}: shot {shot} is marked avoid ({shots[shot]['avoid']})")
            elif not spec.get("legacy_runon"):
                # 1 Dec 2026: beats no longer run on into the next shots; Mark speaks ~2.8 words a second
                secs, have = words_count(text) / 2.8, shots[shot]["end"] - shots[shot]["start"]
                if have * 1.6 < secs - 0.3:
                    errs.append(f"ch{ci} b{bi}: line ~{secs:.1f}s but shot {shot} is {have:.1f}s (split the line "
                                "over more shots, or use FACT)")
            if shot == prev:
                errs.append(f"ch{ci} b{bi}: same shot as the beat before ({shot})")
            prev = shot
            if "[" in text or "]" in text:
                errs.append(f"ch{ci} b{bi}: brackets in spoken text")
    if not 1300 <= total <= 2600:
        errs.append(f"{total} spoken words (want 1,300-2,600 for 9-17 min)")
    th = spec.get("thumbnail") or {}
    if th.get("shot") not in shots:
        errs.append("thumbnail shot missing or unknown")
    if not (th.get("lines") and len(th["lines"]) <= 2 and all(len(x) <= 16 for x in th["lines"])):
        errs.append("thumbnail needs 1-2 lines of at most 16 characters")
    return errs


# ---------------- voice ----------------

def voice(spec: dict, d: Path, tts, cache: Path | None = None) -> list[dict]:
    """One voice file per chapter, reused when its text is unchanged (cache = a folder kept between runs)."""
    out = []
    for ci, ch in enumerate(spec["chapters"]):
        text = " ".join(b[0].strip() for b in ch["beats"])
        key = hashlib.sha1(f"{getattr(tts, 'voice', 'fake')}|{getattr(tts, 'model', '')}|{text}".encode()).hexdigest()[:16]
        mp3, meta = d / f"vo_{ci:02d}_{key}.mp3", d / f"vo_{ci:02d}_{key}.json"
        if cache and (cache / meta.name).exists() and (cache / json.loads((cache / meta.name).read_text())["file"]).exists():
            rec = json.loads((cache / meta.name).read_text())
            shutil.copy(cache / rec["file"], d / rec["file"])
            rec |= {"reused": True}
        else:
            sp = tts.speak(text, mp3)
            rec = {"file": Path(sp.audio).name, "words": [[w.text, w.start, w.end] for w in sp.words],
                   "duration": sp.duration, "usd": sp.usd, "chars": sp.chars, "reused": False}
            meta.write_text(json.dumps(rec))
            if cache:
                cache.mkdir(parents=True, exist_ok=True)
                shutil.copy(sp.audio, cache / rec["file"])
                shutil.copy(meta, cache / meta.name)
        rec["audio"] = str(d / rec["file"])
        rec["dur_file"] = oc._dur(Path(rec["audio"]))
        out.append(rec)
    return out


def beat_times(ch: dict, rec: dict) -> list[tuple[float, float]]:
    """Start/end of each beat inside its chapter audio, from the word timings."""
    words = rec["words"]
    counts = [words_count(b[0]) for b in ch["beats"]]
    total, n = sum(counts), len(words)
    starts, k = [], 0
    for c in counts:
        idx = min(n - 1, round(k * n / total)) if n != total else min(n - 1, k)
        starts.append(0.0 if not starts else words[idx][1])
        k += c
    end = rec["dur_file"] + GAP
    return [(s, starts[i + 1] if i + 1 < len(starts) else end) for i, s in enumerate(starts)]


# ---------------- pictures ----------------

def _conform(src: Path, out: Path, dur: float) -> Path:
    """Official footage at 16:9: letterboxed (as Rockstar's trailers are), exact length."""
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:black,"
          f"fps={FPS},tpad=stop_mode=clone:stop_duration=2,format=yuv420p,setsar=1")
    A.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vf", vf, "-t", f"{dur:.3f}", "-an",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(out)])
    return out


def _card(d: Path, n: int, title: str) -> Path:
    """Chapter card: number + title, lower left, on a soft dark band."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    band = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(band)
    for y in range(H - 360, H):
        dr.line([(0, y), (W, y)], fill=int(190 * (y - (H - 360)) / 360))
    im.putalpha(band)
    im = Image.alpha_composite(Image.new("RGBA", (W, H), (6, 4, 14, 0)), im)
    dr = ImageDraw.Draw(im)
    dr.text((96, H - 250), f"CHAPTER {n}", font=_font("Archivo-Bold.ttf", 40), fill=(255, 214, 224, 255))
    dr.text((96, H - 196), title.upper(), font=_font("Archivo-Black.ttf", 84), fill=(255, 255, 255, 255),
            stroke_width=2, stroke_fill=(0, 0, 0, 255))
    p = d / f"card_{n:02d}.png"
    im.save(p)
    return p


def _callout(d: Path, i: int, text: str) -> Path:
    """A big on-screen fact (number, name, date), upper right."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = _font("Archivo-Black.ttf", 76)
    dr = ImageDraw.Draw(im)
    x0, y0, x1, y1 = dr.textbbox((0, 0), text, font=f)
    tw, th = x1 - x0, y1 - y0
    bx, by = 96, 170
    dr.rounded_rectangle([bx, by, bx + tw + 56, by + th + 44], radius=18, fill=(31, 59, 255, 235))
    dr.text((bx + 28 - x0, by + 22 - y0), text, font=f, fill=(255, 255, 255, 255))
    p = d / f"callout_{i:03d}.png"
    im.save(p)
    return p


def thumbnail(spec: dict, d: Path) -> Path:
    """1280x720: the chosen official frame, the real GTA VI logo, 1-2 huge lines with a dark side fade."""
    th = spec["thumbnail"]
    sh = oc.shots_catalogue()[th["shot"]]
    src = oc.CLIPS / f"{sh['clip']}.mp4"
    t = sh["start"] + (sh["end"] - sh["start"]) * float(th.get("f", 0.5))
    raw = d / "thumb_raw.png"
    crop = oc._letterbox(src, sh["start"] + 0.05)
    # fill 16:9 from the letterbox-free picture, centred on x
    x = float(th.get("x", 0.5))
    A.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf",
           f"{crop}scale=1280:720:force_original_aspect_ratio=increase,"
           f"crop=1280:720:(iw-1280)*{x:.3f}:(ih-720)/2", str(raw)])
    im = Image.open(raw).convert("RGBA")
    side = th.get("side", "left")
    fade = Image.new("L", (1280, 720), 0)
    fd = ImageDraw.Draw(fade)
    for i in range(700):
        xx = i if side == "left" else 1279 - i
        fd.line([(xx, 0), (xx, 720)], fill=max(0, int(215 * (1 - i / 700) ** 1.3)))
    dark = Image.new("RGBA", (1280, 720), (6, 4, 14, 255))
    dark.putalpha(fade)
    im = Image.alpha_composite(im, dark)
    lg = L.logo(BADGE, 300)
    lx = 34 if side == "left" else 1280 - lg.width - 34
    im.alpha_composite(lg, (lx, 18))
    dr = ImageDraw.Draw(im)
    lines = [s.upper() for s in th["lines"]]
    size = 132
    f = _font("Archivo-Black.ttf", size)
    while max(dr.textlength(s, font=f) for s in lines) > 640 and size > 70:
        size -= 6
        f = _font("Archivo-Black.ttf", size)
    y = 720 - 70 - len(lines) * (size + 8)
    colors = [(255, 255, 255, 255), (255, 214, 224, 255)]
    for j, s in enumerate(lines):
        tw = dr.textlength(s, font=f)
        tx = 56 if side == "left" else 1280 - 56 - tw
        dr.text((tx, y), s, font=f, fill=colors[j % 2], stroke_width=6, stroke_fill=(0, 0, 0, 255))
        y += size + 8
    p = d / "thumbnail.jpg"
    im.convert("RGB").save(p, quality=92)
    return p


# ---------------- assembly ----------------

def render(spec: dict, d: Path, recs: list[dict]) -> dict:
    """The finished 16:9 video + its chapter list (for the description)."""
    d.mkdir(parents=True, exist_ok=True)
    segs, overlays, chapters = [], [], []
    t0 = 0.0
    ci_card = 0
    k = 0
    logo_png = L.frame_png(BADGE, d / "logo_corner.png", 230, (W - 190, 110), size=(W, H))
    narr_parts = []
    last_real = None
    used: dict[str, float] = {}
    for ci, (ch, rec) in enumerate(zip(spec["chapters"], recs)):
        times = beat_times(ch, rec)
        chapters.append((t0, ch.get("title") or spec.get("intro_title") or "Intro"))
        if ch.get("title"):
            ci_card += 1
            overlays.append((_card(d, ci_card, ch["title"]), t0 + 0.2, t0 + 3.6))
        for bi, ((s, e), b) in enumerate(zip(times, ch["beats"])):
            dur = max(0.6, e - s)
            raw = d / f"seg_{ci:02d}_{bi:03d}_raw.mp4"
            if b[1] == "FACT":
                # 1 Dec 2026 (owner: pictures often don't match the words): no shot shows this, so the fact itself
                # in big words over the previous picture, blurred (callout = "LINE 1|LINE 2")
                _fact_segment(last_real, str(b[2] or ""), dur, raw)
                segs.append(_conform(raw, d / f"seg_{ci:02d}_{bi:03d}.mp4", dur))
                raw.unlink(missing_ok=True)
                k += 1
                continue
            oc.segment(b[1], raw, dur, offset=used.get(b[1], 0.0), vertical=False)
            used[b[1]] = used.get(b[1], 0.0) + dur + 0.3
            segs.append(_conform(raw, d / f"seg_{ci:02d}_{bi:03d}.mp4", dur))
            last_real = segs[-1]
            raw.unlink(missing_ok=True)
            if len(b) > 2 and b[2]:
                overlays.append((_callout(d, k, str(b[2])), t0 + s + 0.25, t0 + s + min(dur, 4.5)))
            k += 1
        # chapter audio + its pause
        part = d / f"narr_{ci:02d}.wav"
        A.run(["ffmpeg", "-y", "-loglevel", "error", "-i", rec["audio"], "-af",
               f"apad=pad_dur={GAP}", "-ar", "48000", "-ac", "2", str(part)])
        narr_parts.append(part)
        t0 += rec["dur_file"] + GAP
    video = A.concat(segs, d / "video.mp4")
    for s in segs:
        s.unlink(missing_ok=True)
    lst = d / "narr.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in narr_parts))
    narration = d / "narration.wav"
    A.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "pcm_s16le",
           str(narration)])
    duration = oc._dur(video)
    music = ROOT / "assets" / "music" / f"{spec.get('music', 'series_epic_tech')}.mp3"
    plan = A.AudioPlan(narration=narration, music=music if music.exists() else None, music_gain_db=-24.0)
    audio = A.mix_audio(plan, duration, d / "audio.wav")
    overlays.insert(0, (logo_png, 0.0, duration + 1))
    # 11 Dec 2026: a 10-min full-frame gameplay video timed out at 600 s on "medium"
    final = A.finalize(video, audio, None, d / "final.mp4", overlays=overlays, preset="veryfast", timeout=3600)
    return {"video": final, "duration": duration, "chapters": chapters}


def description(spec: dict, chapters: list[tuple[float, str]]) -> str:
    def ts(t: float) -> str:
        t = int(t)
        return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"
    lines = [spec.get("description", "").strip(), "", "Chapters:"]
    lines += [f"{ts(0 if i == 0 else t)} {name}" for i, (t, name) in enumerate(chapters)]
    if spec.get("sources"):
        lines += ["", "Sources:"] + [f"- {u}" for u in spec["sources"]]
    try:      # 4 Dec 2026: creators' free-to-use gameplay, credited as they ask
        from shorts.free_clips import credit_line
        _free = credit_line({str(b[1]).replace("CLIP:", "").rsplit("_", 1)[0] for ch in spec.get("chapters", [])
                             for b in ch.get("beats", []) if "free_" in str(b[1])})
    except Exception:  # noqa: BLE001
        _free = ""
    lines += ["", oc.CREDIT + (" " + _free if _free else ""),
              "Fan commentary. Not affiliated with or endorsed by Rockstar Games or Take-Two Interactive.",
              "Narration voice is AI-generated (ElevenLabs); research and script checked by hand."]
    return "\n".join(lines)


def slug(spec_id: str) -> str:
    return "long-" + re.sub(r"[^a-z0-9-]+", "-", spec_id.lower()).strip("-")


# ---------------- thumbnails v2 (owner, 30 Nov 2026: "not at all catchy or visually striking") ----------------

def thumbnail_still(key: str, lines: list[str], out: Path, side: str = "left", focus_x: float | None = None,
                    zoom: float = 1.0) -> Path:
    """1280x720 click thumbnail from an official 4K still: a big, bright face (punchier colour, a light vignette),
    2 lines of huge text (white + yellow, thick black outline and shadow) on the side away from the face, and the
    real GTA VI logo. Rockstar's official screenshots are far sharper than trailer frames."""
    from PIL import ImageEnhance
    from . import official as OF
    src = Image.open(OF.path_for(key)).convert("RGB")
    fx = focus_x if focus_x is not None else float((OF.catalogue().get(key) or {}).get("focus_x", 0.5))
    # crop to 16:9 around the face, zoomed in so the face is big
    sw, sh = src.size
    ch = int(min(sh, sw * 9 / 16) / zoom)
    cw = int(ch * 16 / 9)
    x0 = int(min(max(fx * sw - cw / 2, 0), sw - cw))
    y0 = int((sh - ch) * 0.35)
    im = src.crop((x0, y0, x0 + cw, y0 + ch)).resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.35)
    im = ImageEnhance.Contrast(im).enhance(1.18)
    im = ImageEnhance.Brightness(im).enhance(1.08).convert("RGBA")
    # side shade behind the text + soft vignette
    shade = Image.new("L", (1280, 720), 0)
    sd = ImageDraw.Draw(shade)
    for i in range(640):
        xx = i if side == "left" else 1279 - i
        sd.line([(xx, 0), (xx, 720)], fill=int(170 * (1 - i / 640) ** 1.6))
    dark = Image.new("RGBA", (1280, 720), (0, 0, 0, 255))
    dark.putalpha(shade)
    im = Image.alpha_composite(im, dark)
    vig = Image.new("L", (1280, 720), 0)
    ImageDraw.Draw(vig).ellipse([-260, -200, 1540, 920], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(120))
    black = Image.new("RGBA", (1280, 720), (0, 0, 0, 255))
    black.putalpha(Image.eval(vig, lambda v: int((255 - v) * 0.55)))
    im = Image.alpha_composite(im, black)
    # text
    dr = ImageDraw.Draw(im)
    lines = [s.upper() for s in lines]
    size = 160
    f = _font("Archivo-Black.ttf", size)
    while max(dr.textlength(s, font=f) for s in lines) > 600 and size > 72:
        size -= 4
        f = _font("Archivo-Black.ttf", size)
    lh = int(size * 1.02)
    y = (720 - lh * len(lines)) // 2 + 40
    cols = [(255, 255, 255, 255), (255, 225, 64, 255)]
    for j, s in enumerate(lines):
        tw = dr.textlength(s, font=f)
        tx = 48 if side == "left" else 1280 - 48 - tw
        sh_layer = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
        ImageDraw.Draw(sh_layer).text((tx + 8, y + 10), s, font=f, fill=(0, 0, 0, 200), stroke_width=10,
                                      stroke_fill=(0, 0, 0, 200))
        im = Image.alpha_composite(im, sh_layer.filter(ImageFilter.GaussianBlur(6)))
        dr = ImageDraw.Draw(im)
        dr.text((tx, y), s, font=f, fill=cols[j % 2], stroke_width=9, stroke_fill=(0, 0, 0, 255))
        y += lh
    lg = L.logo(BADGE, 230)
    im.alpha_composite(lg, (36 if side == "left" else 1280 - lg.width - 36, 22))
    im.convert("RGB").save(out, quality=93)
    return out
