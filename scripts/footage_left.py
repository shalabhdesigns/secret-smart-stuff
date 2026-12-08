"""How many gameplay stories the catalogued free footage can still make (8 Dec 2026).

Owner (8 Dec): alert him when footage runs low, so he can plug in the Phone SSD. A free cut (media branch,
free_<vid>_rNNNN) counts as one story left when no script has used it yet and it has at least 4 catalogued Jason/Lucia
shots.
At 2 gameplay stories a day, fewer than 6 left = under 3 days: the daily run sends the owner one Telegram message.

  python scripts/footage_left.py            prints the count and the cuts; exit code 0
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOW = 6


def main() -> int:
    shots = json.loads((ROOT / "assets/official/shots.json").read_text())["shots"]
    used = set(re.findall(r"CLIP:(free_[A-Za-z0-9_-]+)", (ROOT / "scripts/gta_scripts.py").read_text()))
    cover = set(re.findall(r'"shot": "(free_[A-Za-z0-9_-]+)"', (ROOT / "scripts/gta_scripts.py").read_text()))
    left = defaultdict(list)
    for sid, s in shots.items():
        if not sid.startswith("free_") or s.get("avoid") or sid in used:
            continue
        if re.search(r"\b(Jason|Lucia)\b", s.get("shows", "")):
            left[s["clip"]].append(sid)
    touched = {shots[s]["clip"] for s in used | cover if s in shots}
    usable = {c: v for c, v in left.items() if len(v) >= 4 and c not in touched}
    print(f"stories left: {len(usable)} (low below {LOW})")
    for c, v in sorted(usable.items(), key=lambda kv: -len(kv[1])):
        print(f"  {c}: {len(v)} unused Jason/Lucia shots")
    print("LOW" if len(usable) < LOW else "OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
