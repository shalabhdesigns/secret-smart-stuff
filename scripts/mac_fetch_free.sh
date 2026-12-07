#!/bin/bash
# Download the approved free-to-use GTA 6 gameplay (assets/free/sources.json) on the owner's Mac (4 Dec 2026).
# YouTube refuses downloads from GitHub's servers ("This content isn't available"), but not from a home connection.
# First 8 minutes of each, video only; story playthroughs 20 minutes at 720p WITH the game's voices, into ~/Movies/gta-free. Claude picks the files up from there.
# Run:  curl -fsSL https://raw.githubusercontent.com/shalabhdesigns/secret-smart-stuff/main/scripts/mac_fetch_free.sh | GTA_FREE_DIR="/Volumes/Phone SSD/gta-free" bash
set -euo pipefail
trap "echo; echo Stopped.; exit 130" INT   # Control+C stops the whole run, not just one video
# Videos go to GTA_FREE_DIR (6 Dec 2026: the owner's external "Phone SSD"; default ~/Movies/gta-free).
DIR="${GTA_FREE_DIR:-$HOME/Movies/gta-free}"
case "$DIR" in /Volumes/*)
  VOL=$(echo "$DIR" | cut -d/ -f1-3)
  if [ ! -d "$VOL" ]; then echo "Drive not found: $VOL"; echo "Connected drives:"; ls /Volumes; exit 1; fi ;;
esac
mkdir -p "$DIR"
exec > >(tee "$DIR/run.log") 2>&1      # a log Claude can read on the drive
echo "run $(date)"
# The downloader itself stays on the Mac (~100 MB): external drives (exFAT) cannot hold a Python environment.
VENV="$HOME/.gta-free-venv"
if [ ! -x "$VENV/bin/python" ]; then
  echo "Setting up the downloader (once, about 1 minute)..."
  python3 -m venv "$VENV"
fi
"$VENV/bin/pip" install -q -U pip imageio-ffmpeg
# 6 Dec 2026: macOS's own Python is 3.9, which only gets an OLD yt-dlp that YouTube rejects ("The page needs to be
# reloaded"). So: yt-dlp's standalone Mac app (carries its own Python) + deno (YouTube's JavaScript check).
mkdir -p "$VENV/bin"
curl -fsSL -o "$VENV/bin/yt-dlp" https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp_macos
chmod +x "$VENV/bin/yt-dlp"
if [ ! -x "$VENV/bin/deno" ]; then
  ARCH=$(uname -m); [ "$ARCH" = arm64 ] && DA=aarch64 || DA=x86_64
  curl -fsSL -o "$VENV/deno.zip" "https://github.com/denoland/deno/releases/latest/download/deno-$DA-apple-darwin.zip"
  unzip -oq "$VENV/deno.zip" -d "$VENV/bin" && rm -f "$VENV/deno.zip"
fi
export PATH="$VENV/bin:$PATH"
echo "yt-dlp $("$VENV/bin/yt-dlp" --version), $(deno --version 2>/dev/null | head -1)"
cd "$DIR"
FF=$("$VENV/bin/python" -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())")
# 7 Dec 2026: YUUqKqzF1_8 froze at 7:02 of 8:00 for 2 hours (ffmpeg waiting on a dead connection): -rw_timeout makes
# it give up after 60 s with no data, and a failed video is tried once more before moving on.
# 7 Dec 2026: ffmpeg -i alone exits 1 ("no output file"); with pipefail + set -e that ended the whole run silently.
len() { { "$FF" -i "$1" </dev/null 2>&1 || true; } | sed -n 's/.*Duration: \([0-9]*\):\([0-9]*\):\([0-9]*\).*/\1 \2 \3/p' | awk '{print $1*3600+$2*60+$3}' | head -1; }
# one line per source: id, seconds, max height, a = keep the game's voices (story playthroughs)
LIST=$(curl -fsSL https://raw.githubusercontent.com/shalabhdesigns/secret-smart-stuff/main/assets/free/sources.json \
      | "$VENV/bin/python" -c "import json,sys
src=json.load(sys.stdin)['sources']
for k,v in sorted(src.items(), key=lambda kv: kv[1].get('priority',9)):   # story/mission footage first
    print(k, v.get('max_seconds',480), v.get('max_height',1920), 'a' if v.get('audio') else 'v')")
# 6 Dec 2026: after 16 videos in a row YouTube said "Sign in to confirm you're not a bot" and refused the other 20.
# So: pauses between requests and videos, and on that message one 15-minute wait, then stop cleanly (run it again
# later; files already downloaded are skipped). Never cookies or a login (that would put the owner's account at risk).
BLOCKS=0; N=0
while read -r id secs h mode; do
  [ -z "$id" ] && continue
  # 7 Dec 2026: a dropped connection ("IO Error: -9806") left 7 files cut short (1-70 s), and the old check skipped any
  # file that existed. Now a file counts only with its .ok mark (clean finish) or if it is nearly full length.
  if [ -f "$id.ok" ]; then echo "have $id"; continue; fi
  if [ -f "$id.mp4" ]; then
    have=$(len "$id.mp4"); have=${have:-0}
    if [ "$have" -ge $((secs - 15)) ]; then echo "have $id"; touch "$id.ok"; continue; fi
    echo "  $id is only ${have} s: downloading it again"; rm -f "$id.mp4"
  fi
  if [ "$N" -gt 0 ]; then echo "  (pause 30 s)"; sleep 30; fi
  N=$((N+1))
  echo "Downloading $id ..."
  # 6 Dec 2026: H.264 (avc1) first and NO --force-keyframes-at-cuts, so the clip is copied, not re-encoded on the Mac
  # (re-encoding AV1 ran at 0.5x real time: ~15 min per source). The cut starts at 0, so no keyframe is needed.
  # -S: prefer H.264 (copied, never re-encoded on the Mac) and at most 1080 on the short side (vertical 1080x1920 or
  # landscape 1920x1080; 1440p made 577 MB files). The story playthroughs keep the game's voices.
  if [ "$mode" = a ]; then F="bv*+ba/b"; else F="bv*"; fi
  SORT="vcodec:h264,res:$( [ "$h" -lt 1080 ] && echo "$h" || echo 1080 ),acodec:m4a"
  for try in 1 2; do
    "$VENV/bin/yt-dlp" --no-warnings --ffmpeg-location "$FF" -f "$F" -S "$SORT" --download-sections "*0-$secs" \
      --sleep-requests 1 --sleep-interval 5 --max-sleep-interval 15 --retries 10 --fragment-retries 10 \
      --downloader-args "ffmpeg_i:-reconnect 1 -reconnect_streamed 1 -reconnect_on_network_error 1 -reconnect_delay_max 30 -rw_timeout 60000000" \
      --merge-output-format mp4 --remux-video mp4 -o "%(id)s.%(ext)s" "https://www.youtube.com/watch?v=$id" \
      </dev/null 2>&1 | tee "$DIR/.last.log" || true
    if ls "$id".mp4 >/dev/null 2>&1 && ! grep -q "Error during demuxing\|IO Error" "$DIR/.last.log"; then
      BLOCKS=0; touch "$id.ok"; break
    fi
    if ls "$id".mp4 >/dev/null 2>&1; then
      echo "  connection dropped: $id is only $(len "$id.mp4") s; trying again"; rm -f "$id.mp4"; sleep 20; continue
    fi
    if grep -q "not a bot" "$DIR/.last.log"; then
      # 7 Dec 2026: 2od0N-Lh4Yc gave this message on 3 runs in a row while other videos downloaded fine, so it can be
      # one video, not the whole connection: skip that video; stop only when 3 different videos in a row refuse.
      if [ "$try" = 2 ]; then
        BLOCKS=$((BLOCKS+1)); echo "  skipped $id (YouTube refused it)"
        if [ "$BLOCKS" -ge 3 ]; then echo; echo "YouTube wants a break. Stopped here; run the same command again in 1-2 hours."; break 2; fi
        break
      fi
      echo "  YouTube refused $id. Waiting 2 minutes, then trying once more..."; sleep 120
    else
      if [ "$try" = 1 ]; then echo "  $id failed; trying once more"; rm -f "$id".mp4.part; sleep 20; continue; fi
      echo "  failed: $id"; break
    fi
  done
done <<< "$LIST"
rm -f "$DIR/.last.log"
echo
echo "Done. Files in $DIR:"
ls -lh "$DIR"/*.mp4 2>/dev/null || echo "(none)"
echo "Tell Claude: done"
