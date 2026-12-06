"""Picture-vs-words sheets (1 Dec 2026, owner: "more often than not the voiceover ... does not match what's being shown
on the video, for both short and long videos").

Two sheets, one row per beat: the words spoken in that beat next to what is on screen.
- storyboard(): BEFORE anything is made, from the script and the shot library (3 frames of the exact piece of each
  clip that segment() cuts, or the still; a FACT beat is drawn as its card). Free: no voice, no render.
- from_video(): AFTER the render, from final.mp4 at the beat's real times (2 frames per beat).
Whoever approves a video looks at these and fixes every beat whose picture does not show what is said.
"""
from __future__ import annotations

import json
import re
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

_FONT = Path(__file__).resolve().parents[2] / "assets" / "fonts" / "Inter-Bold.otf"
TW, TH = 216, 384          # 9:16 thumbnails
TEXT_W = 620


def _font(size: int) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(str(_FONT), size)
    except OSError:
        return ImageFont.load_default()


def _frame(src: Path, t: float, out: Path) -> Image.Image | None:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{max(0.0, t):.2f}", "-i", str(src), "-frames:v", "1",
                    "-vf", f"scale={TW * 2}:-2", str(out)])
    if not out.exists():
        return None
    im = Image.open(out).convert("RGB")
    w, h = im.size                                 # centre crop to 9:16, as the Short frames it
    cw = min(w, int(h * 9 / 16))
    im = im.crop(((w - cw) // 2, 0, (w - cw) // 2 + cw, h))
    return im.resize((TW, TH))


def _sheet(rows: list[tuple[list[Image.Image | None], list[str]]], out: Path, title: str) -> Path:
    n_img = max((len(r[0]) for r in rows), default=1)
    W = TW * n_img + TEXT_W
    head = 54
    sheet = Image.new("RGB", (W, head + TH * len(rows)), "white")
    d = ImageDraw.Draw(sheet)
    d.text((12, 12), title[:90], fill=(31, 59, 255), font=_font(26))
    f, fb = _font(21), _font(24)
    for r, (imgs, lines) in enumerate(rows):
        y0 = head + r * TH
        for i, im in enumerate(imgs):
            if im is not None:
                sheet.paste(im, (i * TW, y0))
        y = y0 + 10
        for j, ln in enumerate(lines):
            for w in textwrap.wrap(ln, 46 if j == 1 else 52) or [""]:
                d.text((TW * n_img + 14, y), w, fill=(0, 0, 0) if j == 1 else (90, 90, 90), font=fb if j == 1 else f)
                y += 30 if j == 1 else 26
            y += 6
        d.line((0, y0 + TH - 1, W, y0 + TH - 1), fill=(200, 200, 200), width=2)
    sheet.save(out, quality=78)
    return out


def _fact_tile(base: Image.Image | None, text: str) -> Image.Image:
    from .beats import _fact_card
    from .compose import H, W, Palette
    pal = Palette.from_cfg({"paper": "#FFFFFF", "ink": "#1F3BFF", "accent": "#1F3BFF", "highlight": "#FFD6E0"})
    bg = (base or Image.new("RGB", (TW, TH), (20, 20, 40))).resize((W, H))
    return _fact_card(bg, text, 1.0, pal).convert("RGB").resize((TW, TH))


def storyboard(script: dict, out: Path, work: Path, title: str = "") -> Path:
    """One row per beat from the script (gta_scripts.build output or a long-form chapter's beats)."""
    from shorts import official as of
    from shorts import official_clips as oc
    work.mkdir(parents=True, exist_ok=True)
    cat = oc.shots_catalogue()
    stills = of.catalogue() if hasattr(of, "catalogue") else {}
    rows, last = [], None
    for k, sc in enumerate(script["scenes"]):
        ref = (script.get("images") or {}).get(sc.get("image") or "", "")
        kind, _, sid = ref.partition(":")
        imgs: list[Image.Image | None] = []
        shows = ""
        if kind == "CLIP" and sid in cat:
            sh = cat[sid]
            src = oc.CLIPS / f"{sh['clip']}.mp4"
            if not src.exists() and sh["clip"].startswith("free_"):
                oc.ensure_media(sh["clip"])
            try:
                a, b = oc._shot_piece(src, sh["start"], sh["end"])
            except Exception:  # noqa: BLE001
                a, b = sh["start"], sh["end"]
            imgs = [_frame(src, a + (b - a) * f, work / f"{k}_{i}.jpg") for i, f in enumerate((0.1, 0.5, 0.9))]
            shows = f"{sid} ({b - a:.1f}s): {sh.get('shows', '')}"
        elif kind == "OFFICIAL":
            try:
                v = of.vertical(sid, work / f"{k}_v.png")
                im = Image.open(v).convert("RGB").resize((TW, TH))
            except Exception:  # noqa: BLE001
                im = None
            imgs = [im, None, None]
            shows = f"{sid}: {(stills.get(sid) or {}).get('shows', '')}"
        if sc.get("fact"):
            imgs = [_fact_tile(last, sc["fact"]), None, None]
            shows = f"FACT CARD: {sc['fact']}"
        if imgs and imgs[0] is not None:
            last = imgs[len(imgs) // 2] or imgs[0]
        words = sc["narration"]
        rows.append((imgs, [f"{sc['id']}  ~{len(words.split()) / 2.8:.1f}s spoken" +
                            (f"   label: {sc['callout']}" if sc.get("callout") else ""), words, shows]))
    return _sheet(rows, out, title or script.get("title", ""))


def from_video(d: Path, out: Path | None = None) -> Path:
    """From a finished Short folder (script.json, words.json, captions.ass, final.mp4)."""
    script = json.loads((d / "script.json").read_text())
    words = json.loads((d / "words.json").read_text())
    off = 0.0
    if (d / "captions.ass").exists() and words:
        m = re.search(r"Dialogue: \d+,(\d+):(\d+):([\d.]+)", (d / "captions.ass").read_text())
        if m:
            off = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) - words[0]["start"]
    work = d / "_match"
    work.mkdir(exist_ok=True)
    rows, wi = [], 0
    for k, sc in enumerate(script["scenes"]):
        n = len(sc["narration"].split())
        if wi >= len(words):
            break
        s, e = words[wi]["start"] + off, words[min(wi + n, len(words)) - 1]["end"] + off
        wi += n
        imgs = [_frame(d / "final.mp4", s + (e - s) * f, work / f"{k}_{i}.jpg") for i, f in enumerate((0.25, 0.75))]
        ref = (script.get("images") or {}).get(sc.get("image") or "", "")
        rows.append((imgs, [f"{sc['id']}  {s:.1f}-{e:.1f}s" + (f"   label: {sc['callout']}" if sc.get("callout") else ""),
                            sc["narration"], ("FACT CARD: " + sc["fact"]) if sc.get("fact") else ref]))
    return _sheet(rows, out or d / "match.jpg", "On screen vs spoken: " + script.get("title", ""))
