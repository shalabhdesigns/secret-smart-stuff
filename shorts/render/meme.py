"""M1 meme format (4 Dec 2026, owner: "pathetic ... be ruthless, aggressive").

The GTA 6 Shorts that went viral at launch were not narrated explainers: the second most-viewed TikTok of launch week
(15.9 million views) was a 5-second clip with one relatable line on top ("your man is on a date with Lucia & this is
what mine is doing"); top Shorts were POV/comedy sketches. Our 83 narrated explainers all stopped at ~1,100 people.
M1 = one big line of text (classic meme style: black words on a white box, top third) over 1-3 official shots, music
only, 5-15 s, a seamless loop. Built for sends: a line people send to their partner or friend.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

from .compose import _font

W, H = 1080, 1920


def _wrap(d: ImageDraw.ImageDraw, text: str, font, width: int) -> list[str]:
    lines: list[str] = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=font) <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        lines.append(cur)
    return [x for x in lines if x]


def text_png(text: str, out: Path, top: int = 250, size: int = 76) -> Path:
    """Full-frame transparent PNG: the meme line in black on a white box, top third, inside every feed's safe area."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    while size >= 50:
        f = _font(size, "Black")
        lines = _wrap(d, text, f, 880)
        if len(lines) <= 4:
            break
        size -= 4
    lh = int(size * 1.22)
    box_h = lh * len(lines) + 56
    box_w = max(d.textlength(x, font=f) for x in lines) + 80
    x0 = (W - box_w) / 2
    d.rounded_rectangle([x0, top, x0 + box_w, top + box_h], radius=26, fill=(255, 255, 255, 245))
    y = top + 28
    for ln in lines:
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=(12, 12, 12, 255))
        y += lh
    img.save(out)
    return out
