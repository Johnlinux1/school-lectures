#!/bin/zsh
# sync.sh — makes this folder and its private GitHub repo the same. Safe to run any time, by hand or
# unattended (launchd com.sky.reposync runs it every 30 min; log: ~/Library/Logs/reposync.log).
#  1. commits any Mac edits   2. pulls main   3. merges EVERY other branch (what phone/cloud Claude made)
#  4. pushes main, then deletes the merged branches.
# A clash is never left half-done: the merge is aborted, the branch stays on GitHub, and it says so.
export PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin
cd "${0:A:h}" || exit 1
say(){ print -r -- "$(date '+%d %b %H:%M') ${PWD:t}: $*"; }
[[ -f "$(git rev-parse --git-dir)/MERGE_HEAD" ]] && { say "❌ an unfinished merge is in the folder — ask Claude to finish it"; exit 1; }
[[ $(git branch --show-current) == main ]] || git checkout -q main || { say "❌ can't switch to main"; exit 1; }
[[ -n $(git status --porcelain) ]] && { git add -A; git commit -qm "Mac edits $(date '+%d %b %H:%M')"; }
git fetch -q --prune origin 2>/dev/null || { say "⏸ GitHub unreachable — next run retries"; exit 0; }
try(){ git merge -q --no-edit "$1" >/dev/null 2>&1 && return 0; git merge --abort 2>/dev/null; say "❌ $1 clashes with main — left on GitHub, ask Claude to merge it"; return 1; }
try origin/main || exit 1
done_=()
for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin); do
  [[ $b == origin/main || $b == origin/HEAD || $b == origin ]] && continue
  try "$b" && done_+=("${b#origin/}")
done
git push -q origin main 2>/dev/null || { say "⏸ push failed — next run retries"; exit 0; }
for b in $done_; do git push -q origin --delete "$b" 2>/dev/null && say "merged + deleted $b"; done
[[ ${1:-} == -q ]] || say "✅ synced: $(git log -1 --format='%h %s')"
