"""Free voice engines vs ElevenLabs Mark on a real script (5 Dec 2026, owner: "see if they are good enough
alternatives"). Only engines whose weights allow commercial use: Kokoro-82M (Apache-2.0), Chatterbox (MIT).
VoiceStudio's default OmniVoice weights are CC-BY-NC (non-commercial), so it is not tested.
  python scripts/voice_test.py <out dir> <engine>     engine: kokoro | chatterbox
"""
import json, re, subprocess, sys, time
from pathlib import Path

out, engine = Path(sys.argv[1]), sys.argv[2]
out.mkdir(parents=True, exist_ok=True)
s = json.loads(Path("config/gta_scripts.json").read_text())["gta6-manni-decade"]
text = " ".join(re.sub(r"\[[^\]]*\]", " ", x["narration"]) for x in s["scenes"])
text = re.sub(r"\s+", " ", text).strip()
(out / "script.txt").write_text(text)
report = {}

def mp3(wav, name):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-ac", "1", "-b:a", "128k", str(out / name)])
    Path(wav).unlink()

if engine == "kokoro":
    import numpy as np, soundfile as sf
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="a")
    for voice in ["am_michael", "am_puck", "am_fenrir", "am_eric"]:
        t0 = time.time()
        audio = np.concatenate([a for _, _, a in pipe(text, voice=voice, speed=1.05)])
        sf.write(out / f"{voice}.wav", audio, 24000)
        report[f"kokoro_{voice}"] = {"seconds_audio": round(len(audio) / 24000, 1), "seconds_to_make": round(time.time() - t0, 1)}
        mp3(out / f"{voice}.wav", f"kokoro_{voice}.mp3")
elif engine == "chatterbox":
    import torch, torchaudio as ta
    from chatterbox.tts import ChatterboxTTS
    m = ChatterboxTTS.from_pretrained(device="cpu")
    sents = re.split(r"(?<=[.?!])\s+", text)
    for ex, cfg in [(0.5, 0.5), (0.8, 0.3)]:
        t0 = time.time()
        parts = [m.generate(x, exaggeration=ex, cfg_weight=cfg) for x in sents]
        wav = torch.cat(parts, dim=1)
        ta.save(str(out / f"cb_{ex}.wav"), wav, m.sr)
        report[f"chatterbox_exag{ex}"] = {"seconds_audio": round(wav.shape[1] / m.sr, 1), "seconds_to_make": round(time.time() - t0, 1)}
        mp3(out / f"cb_{ex}.wav", f"chatterbox_exag{ex}.mp3")
(out / f"report_{engine}.json").write_text(json.dumps(report, indent=1))
print(json.dumps(report, indent=1))
