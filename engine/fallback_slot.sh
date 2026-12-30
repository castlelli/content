#!/usr/bin/env bash
# Uso: fallback_slot.sh AAAA-MM-DD HHMM <url-do-post>
# Acha a nota do horário (main primeiro, depois a branch mais recente) e garante
# o comentário fixado e o de fontes. Use quando a Action não rodou.
set -euo pipefail
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.quotepath GIT_CONFIG_VALUE_0=false
cd "$(dirname "$0")/.."
posts_root="${POSTS_ROOT:-linkedin}"
day="$1"; hhmm="$2"; url="$3"
git fetch -q origin '+refs/heads/*:refs/remotes/origin/*'
best=""; bestts=0
for b in origin/main $(git branch -r | grep -v -e HEAD -e 'origin/main$'); do
  f=$(git ls-tree --name-only "$b" "$posts_root/${day:0:7}/$day/" 2>/dev/null | grep -E "/$hhmm - [^/]+\.md$" | head -1 || true)
  [ -z "$f" ] && continue
  ts=$(git log -1 --format=%ct "$b" -- "$f")
  if [ "$b" = origin/main ]; then best="$b:$f"; break; fi
  if [ "$ts" -gt "$bestts" ]; then best="$b:$f"; bestts=$ts; fi
done
[ -z "$best" ] && { echo "nenhuma nota para $day $hhmm"; exit 2; }
echo "usando $best"
tmp=$(mktemp); git show "$best" > "$tmp"
python3 -I engine/ensure_comments.py "$url" "$tmp"
