#!/usr/bin/env bash
# Polls origin/main every 5 s (separate read-only clone). Exits, printing the diff, the moment
# 4/from-claude.md changes. A HALT line in 4/from-claude.md or 0/status.md runs the kill switch at once.
W=/home/user/rockets-watch; R=/home/user/rockets
h() { git -C $W rev-parse "origin/main:$1" 2>/dev/null; }
git -C $W fetch -q --depth 5 origin main; git -C $W reset -q --hard origin/main; old=$(h 4/from-claude.md)$(h 0/urgent.md)
while true; do
  sleep 5
  git -C $W fetch -q --depth 5 origin main 2>/dev/null || continue
  if git -C $W show origin/main:4/from-claude.md origin/main:0/status.md 2>/dev/null | grep -qE '^\s*(#+\s*)?\**HALT\**\b'; then
    $R/4/ops/halt.sh; echo "HALT SEEN: kill switch run"; exit 0
  fi
  new=$(h 4/from-claude.md)$(h 0/urgent.md)
  if [ "$new" != "$old" ]; then
    echo "FROM-CLAUDE OR URGENT CHANGED $(date -u +%H:%M:%S)"
    git -C $W diff HEAD origin/main -- 4/from-claude.md 0/urgent.md | grep '^+' | grep -v '^+++' | cut -c2- | tail -60; git -C $W reset -q --hard origin/main
    exit 0
  fi
done
