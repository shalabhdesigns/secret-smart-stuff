#!/usr/bin/env bash
# Publish the review bundle for a job: a pre-release holding the MP4 + files, and an issue.
set -euo pipefail
JOB="${1:?job id}"
D="build/$JOB"
TAG="review-$JOB"
# media.tgz keeps the pictures, voice and timings so a "fix" can re-render without paying again
# (built outside the folder it archives: tar fails if its own output appears while reading)
tmp=$(mktemp -d)
tar -czf "$tmp/media.tgz" -C "$D" --exclude=./final.mp4 --exclude=./video.mp4 --exclude=./mix.wav --exclude=./mix.bed.wav --exclude=./media.tgz --exclude=./prior .
mv "$tmp/media.tgz" "$D/media.tgz"
[ "${SHORTS_NO_GITHUB:-}" = "1" ] && { echo "SHORTS_NO_GITHUB=1: skipping release/issue for $JOB"; exit 0; }
gh label create review --color 1D76DB 2>/dev/null || true
files=("$D/final.mp4" "$D/metadata.json" "$D/script.json" "$D/review.md" "$D/media.tgz")
[ -f "$D/cover.jpg" ] && files+=("$D/cover.jpg")
[ -f "$D/match.jpg" ] && files+=("$D/match.jpg")     # 1 Dec 2026: picture vs words, beat by beat
if gh release view "$TAG" >/dev/null 2>&1; then
  gh release upload "$TAG" "${files[@]}" --clobber
else
  gh release create "$TAG" "${files[@]}" --prerelease --title "Review: $JOB" --notes "Review bundle for $JOB (not published)."
fi
# owner away (config quiet_from/quiet_until): no review issue, so GitHub sends him no e-mail
if python -c 'import sys; sys.path.insert(0, "."); from shorts.notify import quiet_now; sys.exit(0 if quiet_now() else 1)' 2>/dev/null; then
  echo "quiet mode: review issue skipped for $JOB"; exit 0
fi
url=$(gh release view "$TAG" --json assets -q '.assets[] | select(.name=="final.mp4") | .url')
{
  echo "<!-- job:$JOB -->"
  echo "🎬 **Watch the Short:** $url"
  echo
  cat "$D/review.md"
} > issue.md
existing=$(gh issue list --label review --state open --limit 100 --json number,body \
  -q ".[] | select(.body | contains(\"<!-- job:$JOB -->\")) | .number" | head -1)
if [ -n "$existing" ]; then
  gh issue comment "$existing" --body-file issue.md
else
  title=$(python -c 'import json,sys; print(json.load(open(sys.argv[1]))["title"][:80])' "$D/metadata.json")
  gh issue create --label review --title "Review: $title" --body-file issue.md
fi
