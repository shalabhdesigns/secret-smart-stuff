"""Picture-vs-words storyboards BEFORE anything is made (1 Dec 2026, owner: the pictures often don't match the words).

PYTHONPATH=. python3 scripts/storyboard.py <out dir> gta6-topic-a,gta6-topic-b      (Shorts, from config/gta_scripts.json)
PYTHONPATH=. python3 scripts/storyboard.py <out dir> long:<spec id>                (a long video, one sheet per chapter)
PYTHONPATH=. python3 scripts/storyboard.py <out dir> library[:<from>-<to>]          (every clip shot: 3 frames of the piece
                                                                                     a beat really shows + its description)
PYTHONPATH=. python3 scripts/storyboard.py <out dir> render:<topic>                (4 Dec 2026: a full DRY render, no paid
                                                                                     calls: final.mp4 with a fake voice +
                                                                                     a frame sheet, to check the layout)
Needs the official clips and stills (the storyboard workflow restores them from the Actions cache).
Look at every row: the picture must show what the words say (who, where, what happens). If not, pick another shot,
use a FACT card, or drop the line.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from shorts.render import matchsheet  # noqa: E402


def main(out: Path, which: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for item in [x.strip() for x in which.split(",") if x.strip()]:
        if item.startswith("render:"):
            render(out, item[7:])
        elif item.startswith("library"):
            library(out, item)
        elif item.startswith("long:"):
            sid = item[5:]
            spec = json.loads((ROOT / "config" / "longform" / f"{sid}.json").read_text())
            for n, ch in enumerate(spec["chapters"]):
                images, scenes = {}, []
                for i, beat in enumerate(ch["beats"], 1):
                    line, shot = beat[0], beat[1]
                    call = beat[2] if len(beat) > 2 else None
                    if shot == "FACT":
                        scenes.append({"id": f"c{n}b{i}", "narration": line, "image": scenes[-1]["image"] if scenes
                                       else None, "fact": call})
                        continue
                    key = f"img{len(images) + 1}"
                    images[key] = shot if ":" in shot else f"CLIP:{shot}"
                    scenes.append({"id": f"c{n}b{i}", "narration": line, "image": key, "callout": call})
                p = matchsheet.storyboard({"images": images, "scenes": scenes}, out / f"{sid}_ch{n:02d}.jpg",
                                          out / "_work" / f"{sid}_{n}", title=f"{sid} ch {n}: {ch.get('title') or 'cold open'}")
                print(p)
        else:
            s = json.loads((ROOT / "config" / "gta_scripts.json").read_text())[item]
            print(matchsheet.storyboard(s, out / f"{item}.jpg", out / "_work" / item))


def render(out: Path, topic: str) -> None:
    """Dry render of a queued Short (config/daily_queue.json): real clips and overlays, fake voice, no paid calls."""
    import subprocess
    import tempfile
    from shorts.config import load
    from shorts.pipeline import Pipeline
    item = next(x for x in json.loads((ROOT / "config" / "daily_queue.json").read_text())["queue"] if x["topic"] == topic)
    tmp = Path(tempfile.mkdtemp())
    cfg = load(mode="dry_run")
    cfg.pipeline["paths"] = {"state_db": str(tmp / "s.db"), "build_dir": str(tmp / "build")}
    p = Pipeline(cfg)
    td = item["topic_def"]
    p.state.upsert_topic(topic, td["title"], notes=json.dumps(td["notes"]), status="queued")
    job = p.produce(topic)
    d = tmp / "build" / job
    print(job, p.state.get_job(job)["status"])
    if p.state.get_job(job)["status"] == "failed":       # 6 Dec 2026: say why (the errors only went to the temp db)
        with p.state.tx() as db:
            for r in db.execute("select level, message from events order by rowid desc limit 6"):
                print("  ", tuple(r))
    if (d / "final.mp4").exists():
        (out / f"{topic}_dry.mp4").write_bytes((d / "final.mp4").read_bytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(d / "final.mp4"), "-vf",
                        "fps=1,scale=270:-2,tile=6x2", "-frames:v", "1", str(out / f"{topic}_frames.jpg")])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.5", "-i", str(d / "final.mp4"), "-frames:v", "1",
                        str(out / f"{topic}_full.jpg")])
    for f in ("match.jpg", "cover.jpg"):
        if (d / f).exists():
            (out / f"{topic}_{f}").write_bytes((d / f).read_bytes())


def library(out: Path, item: str, per: int = 12) -> None:
    from concurrent.futures import ThreadPoolExecutor
    from PIL import Image
    from shorts import official_clips as oc
    cat = oc.shots_catalogue()
    ids = [k for k, v in sorted(cat.items(), key=lambda kv: (kv[1]["clip"], kv[1]["start"]))
           if (oc.CLIPS / f"{v['clip']}.mp4").exists()]
    if ":" in item:
        a, b = (int(x) for x in item.split(":")[1].split("-"))
        ids = ids[a:b]
    work = out / "_work" / "lib"
    work.mkdir(parents=True, exist_ok=True)

    def one(k):
        v = cat[k]
        src = oc.CLIPS / f"{v['clip']}.mp4"
        try:
            a, b = oc._shot_piece(src, v["start"], v["end"])
        except Exception:  # noqa: BLE001
            a, b = v["start"], v["end"]
        imgs = [matchsheet._frame(src, a + (b - a) * f, work / f"{k}_{i}.jpg") for i, f in enumerate((0.1, 0.5, 0.9))]
        return imgs, [f"{k}   piece {b - a:.1f}s of {v['end'] - v['start']:.1f}s", v.get("shows", ""),
                      ("AVOID: " + v["avoid"]) if v.get("avoid") else ""]
    with ThreadPoolExecutor(6) as ex:
        rows = list(ex.map(one, ids))
    for s in range(0, len(rows), per):
        print(matchsheet._sheet(rows[s:s + per], out / f"library_{s // per:02d}.jpg",
                                f"shot library {s + 1}-{min(s + per, len(rows))} of {len(rows)}"))
    Image.new("RGB", (1, 1)).save(work / "done.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
