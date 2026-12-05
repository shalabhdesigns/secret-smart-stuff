"""Clarity check for voice samples: Whisper transcribes each one; compare to the script word by word."""
import difflib, json, re, sys
from pathlib import Path
from faster_whisper import WhisperModel

d = Path(sys.argv[1])
m = WhisperModel("small.en", device="cpu", compute_type="int8")
ref = re.findall(r"[a-z0-9']+", (d / "script.txt").read_text().lower())
res = {}
for f in sorted(d.glob("*.mp3")):
    segs, _ = m.transcribe(str(f), beam_size=5, word_timestamps=True)
    segs = list(segs)
    hyp = re.findall(r"[a-z0-9']+", " ".join(s.text for s in segs).lower())
    sm = difflib.SequenceMatcher(None, ref, hyp)
    words = [w for s in segs for w in (s.words or [])]
    gaps = [round(b.start - a.end, 2) for a, b in zip(words, words[1:]) if b.start - a.end > 0.6]
    dur = words[-1].end - words[0].start if words else 0
    res[f.name] = {"match_to_script": round(sm.ratio(), 3), "words_per_min": round(len(words) / dur * 60) if dur else 0,
                   "long_pauses": len(gaps),
                   "differences": [(" ".join(ref[a:b]), " ".join(hyp[c:e])) for op, a, b, c, e in sm.get_opcodes() if op != "equal"][:15]}
    print(f.name, res[f.name])
(d / "asr_check.json").write_text(json.dumps(res, indent=1))
