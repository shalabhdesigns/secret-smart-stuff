"""Picture-vs-words storyboards BEFORE anything is made (1 Dec 2026, owner: the pictures often don't match the words).

PYTHONPATH=. python3 scripts/storyboard.py <out dir> gta6-topic-a,gta6-topic-b      (Shorts, from config/gta_scripts.json)
PYTHONPATH=. python3 scripts/storyboard.py <out dir> long:<spec id>                (a long video, one sheet per chapter)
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
        if item.startswith("long:"):
            sid = item[5:]
            spec = json.loads((ROOT / "config" / "longform" / f"{sid}.json").read_text())
            for n, ch in enumerate(spec["chapters"]):
                images, scenes = {}, []
                for i, beat in enumerate(ch["beats"], 1):
                    line, shot = beat[0], beat[1]
                    call = beat[2] if len(beat) > 2 else None
                    key = f"img{len(images) + 1}"
                    images[key] = shot if ":" in shot else f"CLIP:{shot}"
                    scenes.append({"id": f"c{n}b{i}", "narration": line, "image": key, "callout": call})
                p = matchsheet.storyboard({"images": images, "scenes": scenes}, out / f"{sid}_ch{n:02d}.jpg",
                                          out / "_work" / f"{sid}_{n}", title=f"{sid} ch {n}: {ch.get('title') or 'cold open'}")
                print(p)
        else:
            s = json.loads((ROOT / "config" / "gta_scripts.json").read_text())[item]
            print(matchsheet.storyboard(s, out / f"{item}.jpg", out / "_work" / item))


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
