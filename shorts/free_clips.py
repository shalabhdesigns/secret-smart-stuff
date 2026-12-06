"""Free-to-use GTA 6 GAMEPLAY footage from creators who publish it for reuse (4 Dec 2026, owner: "use their videos
for real clips"). Real gameplay is what viral GTA 6 Shorts have and trailer footage doesn't.

Rules (assets/free/sources.json, committed):
- Only videos whose uploader says, on the video or playlist, that the footage is free to use / no copyright /
  Creative Commons. The exact words, the URL and the date we read them are stored per source.
- Credit every source used in the video's description, as the uploader asks (shorts/pipeline.py adds it).
- Never re-upload a source video, or long stretches of it, as "no copyright gameplay" (Orbital forbids it, and it is
  not what we make): we cut short shots into our own edits, muted, with our own music, captions and story.
- Game audio is always dropped (in-game radio music gets Content ID claims; Dexerto, Nov 2026).

Like the Rockstar clips, the files are never committed (public repo): a GitHub runner downloads them with yt-dlp
into assets/official/clips/free_<id>.mp4, the same Actions cache every workflow restores, and shot ids work exactly
like Rockstar shots (CLIP:free_<id>_<start*10>).

  python -m shorts.free_clips discover <out dir>          candidates.json: search results + channel uploads with
                                                          their descriptions and licence, for Claude to vet
  python -m shorts.free_clips fetch <out dir> [ids]       download approved sources (default: all in sources.json),
                                                          detect shots, contact sheets for describing them
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from .official_clips import BASE, CLIPS, _dur, contact_sheets, detect_shots

FREE = Path(__file__).resolve().parents[1] / "assets" / "free"
SOURCES = FREE / "sources.json"
MAX_SECONDS = 480          # first 8 minutes of each source: plenty of shots, keeps the Actions cache small

QUERIES = [
    "GTA 6 no copyright gameplay",
    "GTA 6 free to use gameplay",
    "GTA VI no copyright gameplay",
    "GTA 6 gameplay no copyright vertical",
    "GTA 6 no copyright gameplay 4K",
    "GTA 6 copyright free gameplay for shorts",
    "GTA 6 gameplay free to use no commentary",
    "GTA 6 Lucia gameplay no copyright",
    "GTA 6 Jason gameplay no copyright",
    "GTA 6 police chase gameplay no copyright",
]
CHANNELS = [   # channels found 4 Dec 2026 that publish GTA 6 gameplay for reuse (their uploads are vetted one by one)
    "https://www.youtube.com/@orbitalncg/videos",
]
FREE_WORDS = re.compile(r"no[ -]?copyright|free to use|free-to-use|creative commons|copyright[ -]free|royalty[ -]free|"
                        r"use (it|this|them) (in|for) your|feel free to use", re.I)


def sources() -> dict:
    return json.loads(SOURCES.read_text()).get("sources", {}) if SOURCES.exists() else {}


def credit_line(clip_ids: set[str]) -> str:
    """Description credit for the free sources a video used (empty if none)."""
    src = sources()
    used = []
    for c in sorted(clip_ids):
        vid = re.sub(r"_r\d{4}$", "", c[5:]) if c.startswith("free_") else None     # free_<vid> or free_<vid>_r0125
        s = src.get(vid or "")
        if s and s["channel"] not in [u[0] for u in used]:
            used.append((s["channel"], s.get("channel_url") or s["url"]))
    if not used:
        return ""
    return "Gameplay footage: " + "; ".join(f"{n} ({u})" for n, u in used) + " - shared free to use by its creator(s)."


def _ytdlp_json(args: list[str], timeout: int = 300) -> list[dict]:
    r = subprocess.run(["yt-dlp", "--no-warnings", "--ignore-errors", "-J", *args], capture_output=True, text=True,
                       timeout=timeout)
    if r.returncode != 0 and not r.stdout.strip():
        print(f"  yt-dlp {' '.join(args)[:80]}: {r.stderr[-300:]}")
        return []
    try:
        j = json.loads(r.stdout)
    except json.JSONDecodeError:
        return []
    if not isinstance(j, dict):
        print(f"  yt-dlp {' '.join(args)[:80]}: no data ({r.stderr[-200:].strip()})")
        return []
    return [e for e in (j.get("entries") or [j]) if isinstance(e, dict)]


def discover(out: Path, per_query: int = 25) -> list[dict]:
    """Search results and channel uploads, each with its description and licence."""
    out.mkdir(parents=True, exist_ok=True)
    ids: dict[str, str] = {}
    flat: dict[str, dict] = {}
    for q in QUERIES:
        for e in _ytdlp_json(["--flat-playlist", f"ytsearch{per_query}:{q}"]):
            if e and e.get("id"):
                ids.setdefault(e["id"], q)
                flat.setdefault(e["id"], e)
    for ch in CHANNELS:
        for e in _ytdlp_json(["--flat-playlist", "--playlist-end", "60", ch]):
            if e and e.get("id"):
                ids.setdefault(e["id"], ch)
                flat.setdefault(e["id"], e)
    print(f"{len(ids)} candidate videos")
    rows = []
    fails = 0
    for vid, why in ids.items():
        # 4 Dec 2026: YouTube often refuses GitHub's servers; after 5 refusals in a row keep the search data only
        got = [] if fails >= 5 else _ytdlp_json(["--skip-download", f"https://www.youtube.com/watch?v={vid}"], timeout=60)
        fails = 0 if got else fails + 1
        j = got[0] if got else flat[vid]
        desc = j.get("description") or ""
        rows.append({"id": vid, "found_by": why, "title": j.get("title"), "channel": j.get("channel"),
                     "channel_url": j.get("channel_url"), "duration": j.get("duration"),
                     "width": j.get("width"), "height": j.get("height"), "views": j.get("view_count"),
                     "uploaded": j.get("upload_date"), "license": j.get("license"),
                     "free_words": sorted({m.group(0).lower() for m in FREE_WORDS.finditer(desc + " " + (j.get("title") or ""))}),
                     "description": desc[:2500]})
    rows.sort(key=lambda r: (-(len(r["free_words"]) > 0), -(r["views"] or 0)))
    (out / "candidates.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    print(f"{len(rows)} read; {sum(1 for r in rows if r['free_words'])} say they are free to use")
    return rows


def fetch(out: Path, only: list[str] | None = None) -> dict:
    """Download approved sources (video only, first MAX_SECONDS), detect shots, make contact sheets."""
    out.mkdir(parents=True, exist_ok=True)
    CLIPS.mkdir(parents=True, exist_ok=True)
    src = sources()
    todo = [v for v in (only or list(src)) if v in src]
    tmp = CLIPS / "_dl"
    tmp.mkdir(exist_ok=True)
    done = []
    for vid in todo:
        dst = CLIPS / f"free_{vid}.mp4"
        if dst.exists() and _dur(dst) > 5:
            done.append(vid)
            continue
        for f in tmp.glob("*"):
            f.unlink()
        # 4 Dec 2026: YouTube refuses downloads from GitHub's servers, so the owner's Mac downloads them
        # (scripts/mac_fetch_free.sh) and Claude puts them in the draft release "free-src"; the workflow restores
        # that release into clips/_src/ first. yt-dlp here is the fallback.
        pre = sorted((CLIPS / "_src").glob(f"{vid}.*")) if (CLIPS / "_src").exists() else []
        if not pre and src[vid].get("direct_url"):      # the creator's own download link (no YouTube needed)
            r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-user_agent", "Mozilla/5.0", "-t", str(MAX_SECONDS),
                                "-i", src[vid]["direct_url"], "-an", "-c:v", "copy", str(tmp / "src.mp4")],
                               capture_output=True, text=True, timeout=1500)
            if r.returncode == 0 and (tmp / "src.mp4").exists():
                pre = [tmp / "src.mp4"]
            else:
                print(f"  {vid}: direct link FAILED {r.stderr[-300:]}")
        if pre and pre[0].parent == tmp:
            r = subprocess.CompletedProcess([], 0, "", "")
        elif pre:
            pre[0].rename(tmp / f"src{pre[0].suffix}")
            r = subprocess.CompletedProcess([], 0, "", "")
        else:
            r = subprocess.run(["yt-dlp", "--no-warnings", "-f", "bv*[height<=1920][vcodec!=none]/bv*/b",
                                "--download-sections", f"*0-{MAX_SECONDS}", "--force-keyframes-at-cuts",
                                "-o", str(tmp / "src.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"],
                               capture_output=True, text=True, timeout=1500)
        got = sorted(tmp.glob("src.*"))
        if r.returncode != 0 or not got:
            print(f"  {vid}: download FAILED {r.stderr[-400:]}")
            continue
        probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                "stream=width,height", "-of", "csv=p=0", str(got[0])], capture_output=True, text=True)
        w, h = (int(x) for x in probe.stdout.strip().split(",")[:2])
        scale = "scale=1080:-2" if h > w else "scale=-2:1080"     # vertical sources stay full 1080x1920
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(got[0]), "-an", "-t", str(MAX_SECONDS),
                            "-vf", f"{scale}:flags=lanczos,fps=30", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "22", "-pix_fmt", "yuv420p", str(dst)], capture_output=True, text=True)
        if r.returncode != 0:
            print(f"  {vid}: convert FAILED {r.stderr[-300:]}")
            dst.unlink(missing_ok=True)
            continue
        print(f"  free_{vid}: {_dur(dst):.0f} s, source {w}x{h}")
        done.append(vid)
    for f in tmp.glob("*"):
        f.unlink()
    tmp.rmdir()
    shots = {k: v for k, v in detect_shots(min_len=1.5).items() if k.startswith("free_") and k[5:] in done}
    # gameplay has few hard cuts: split long stretches into 6 s pieces so each can be described on its own
    for k, lst in shots.items():
        split = []
        for s, e in lst:
            while e - s > 9:
                split.append([round(s, 2), round(s + 6, 2)])
                s += 6
            split.append([round(s, 2), round(e, 2)])
        shots[k] = split
    raw = FREE / "shots_raw_free.json"
    old = json.loads(raw.read_text()) if raw.exists() else {}
    old.update(shots)
    raw.write_text(json.dumps(old, indent=1))
    sheets = contact_sheets(shots, out, per=20)
    print(f"{sum(len(v) for v in shots.values())} shots in {len(shots)} sources; {len(sheets)} sheets")
    return {"sources": done, "shots": {k: len(v) for k, v in shots.items()}}


if __name__ == "__main__":
    cmd, o = sys.argv[1], Path(sys.argv[2])
    if cmd == "discover":
        discover(o)
    elif cmd == "fetch":
        fetch(o, [x for x in (sys.argv[3] if len(sys.argv) > 3 else "").split(",") if x] or None)
