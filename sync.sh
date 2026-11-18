#!/bin/zsh
# sync.sh — bring phone/cloud Claude work home (school-lectures repo). Run on the Mac: ./sync.sh
# Pulls main, merges every claude/* branch the cloud made, pushes main, deletes those branches.
set -e
cd "${0:A:h}"
[[ -n $(git status --porcelain) ]] && { git add -A; git commit -qm "Mac edits before sync"; }
git fetch -q --prune origin
git checkout -q main
git merge -q --ff-only origin/main 2>/dev/null || git merge -q --no-edit origin/main
for b in $(git branch -r --format='%(refname:short)' | grep '^origin/claude/'); do
  echo "merging $b"
  if git merge -q --no-edit "$b"; then
    git push -q origin --delete "${b#origin/}"
  else
    git merge --abort; echo "❌ $b conflicts — ask Claude to merge it by hand"
  fi
done
git push -q origin main
echo "✅ synced: $(git log -1 --format='%h %s')"
