#!/bin/bash
# Download the approved free-to-use GTA 6 gameplay (assets/free/sources.json) on the owner's Mac (4 Dec 2026).
# YouTube refuses downloads from GitHub's servers ("This content isn't available"), but not from a home connection.
# First 8 minutes of each, video only; story playthroughs 20 minutes at 720p WITH the game's voices, into ~/Movies/gta-free. Claude picks the files up from there.
# Run:  curl -fsSL https://raw.githubusercontent.com/shalabhdesigns/secret-smart-stuff/main/scripts/mac_fetch_free.sh | bash
set -euo pipefail
DIR="$HOME/Movies/gta-free"
mkdir -p "$DIR"
cd "$DIR"
if [ ! -x .venv/bin/yt-dlp ]; then
  echo "Setting up the downloader (once, about 1 minute)..."
  python3 -m venv .venv
  .venv/bin/pip install -q -U pip yt-dlp imageio-ffmpeg
fi
.venv/bin/pip install -q -U yt-dlp >/dev/null 2>&1 || true
FF=$(.venv/bin/python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())")
# one line per source: id, seconds, max height, a = keep the game's voices (story playthroughs)
LIST=$(curl -fsSL https://raw.githubusercontent.com/shalabhdesigns/secret-smart-stuff/main/assets/free/sources.json \
      | .venv/bin/python -c "import json,sys
for k,v in json.load(sys.stdin)['sources'].items():
    print(k, v.get('max_seconds',480), v.get('max_height',1920), 'a' if v.get('audio') else 'v')")
echo "$LIST" | while read -r id secs h mode; do
  [ -z "$id" ] && continue
  if ls "$id".mp4 >/dev/null 2>&1; then echo "have $id"; continue; fi
  echo "Downloading $id ..."
  if [ "$mode" = a ]; then F="bv*[height<=$h][ext=mp4]+ba[ext=m4a]/b[height<=$h]"; else F="bv*[height<=$h][ext=mp4]/bv*[height<=$h]/bv*"; fi
  .venv/bin/yt-dlp --no-warnings --ffmpeg-location "$FF" -f "$F" --download-sections "*0-$secs" --force-keyframes-at-cuts \
    --merge-output-format mp4 --remux-video mp4 -o "%(id)s.%(ext)s" "https://www.youtube.com/watch?v=$id" </dev/null || echo "  failed: $id"
done
echo
echo "Done. Files in $DIR:"
ls -lh "$DIR"/*.mp4 2>/dev/null || echo "(none)"
echo "Tell Claude: done"
