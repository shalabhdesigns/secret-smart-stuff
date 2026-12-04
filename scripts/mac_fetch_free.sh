#!/bin/bash
# Download the approved free-to-use GTA 6 gameplay (assets/free/sources.json) on the owner's Mac (4 Dec 2026).
# YouTube refuses downloads from GitHub's servers ("This content isn't available"), but not from a home connection.
# Video only (no game audio), first 8 minutes of each, into ~/Movies/gta-free. Claude picks the files up from there.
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
IDS=$(curl -fsSL https://raw.githubusercontent.com/shalabhdesigns/secret-smart-stuff/main/assets/free/sources.json \
      | .venv/bin/python -c "import json,sys; print(' '.join(json.load(sys.stdin)['sources']))")
for id in $IDS; do
  if ls "$id".mp4 >/dev/null 2>&1; then echo "have $id"; continue; fi
  echo "Downloading $id ..."
  .venv/bin/yt-dlp --no-warnings --ffmpeg-location "$FF" \
    -f "bv*[height<=1920][ext=mp4]/bv*[height<=1920]/bv*" --download-sections "*0-480" --force-keyframes-at-cuts \
    --remux-video mp4 -o "%(id)s.%(ext)s" "https://www.youtube.com/watch?v=$id" || echo "  failed: $id"
done
echo
echo "Done. Files in $DIR:"
ls -lh "$DIR"/*.mp4 2>/dev/null || echo "(none)"
echo "Tell Claude: done"
