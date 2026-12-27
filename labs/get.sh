#!/usr/bin/env bash
# Brings your copy to the start of a week:   ./labs/get.sh 4
# Nothing is lost. Your open work is saved in a commit first, and your own files stay.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ "${1:-}" =~ ^[0-9]{1,2}$ ]] || { echo "Which week? For example:  ./labs/get.sh 4"; exit 1; }
WEEK=$(printf '%02d' "$((10#$1))"); COURSE=${COURSE_URL:-$(cat labs/course-url)}
if [ -f "$(git rev-parse --git-dir)/MERGE_HEAD" ]; then echo "A merge is still open. Finish it, or type:  git merge --abort"; exit 1; fi
if [ -n "$(git status --porcelain)" ]; then git add -A; git commit -qm "My work before Week $((10#$WEEK))"; echo "Your open work is saved in a commit."; fi
[ "$(git branch --show-current)" = main ] || git switch -q main
if ! git fetch -q "$COURSE" "week-$WEEK/start"; then echo "Week $((10#$WEEK)) is not online yet, or the internet is gone."; exit 1; fi
git checkout FETCH_HEAD -- .
if git diff --cached --quiet; then echo "You already have the files of Week $((10#$WEEK))."
else N=$(git diff --cached --name-only | wc -l); git commit -qm "Start of Week $((10#$WEEK))"; echo "Week $((10#$WEEK)) is ready: $N files are new or changed."; fi
if git remote get-url origin >/dev/null 2>&1; then
  git push -q origin main 2>/tmp/push.txt && echo "Your copy on GitHub is up to date." || { echo "GitHub did not take the push:"; tail -3 /tmp/push.txt; echo "Is main protected? Set the rule to Disabled and type:  git push"; }
fi
[ -f "labs/week-$WEEK/README.md" ] && echo "Now open labs/week-$WEEK/README.md" || true
