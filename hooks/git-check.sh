#!/bin/sh
# Stop hook: if a tracked repository has uncommitted or unpushed work, ask Claude to update git before ending.
input=$(cat)
[ "$(printf '%s' "$input" | jq -r '.stop_hook_active // false')" = "true" ] && exit 0

cwd=$(printf '%s' "$input" | jq -r '.cwd // empty')
current=$([ -n "$cwd" ] && git -C "$cwd" rev-parse --show-toplevel 2>/dev/null)
pending=""
for repo in "$HOME/.claude" "$HOME"/git/*/ "$current"; do
  [ -n "$repo" ] && [ -d "$repo/.git" ] || continue
  case "$pending" in *"$repo:"*) continue ;; esac
  dirty=$(git -C "$repo" status --porcelain 2>/dev/null)
  ahead=$(git -C "$repo" rev-list --count '@{u}..HEAD' 2>/dev/null || echo 0)
  if [ -n "$dirty" ] || [ "$ahead" != "0" ]; then pending="$pending $repo: uncommitted=$([ -n "$dirty" ] && echo yes || echo no), unpushed=$ahead;"; fi
done

[ -z "$pending" ] && exit 0
jq -n --arg r "Git is not up to date:$pending Review the changes, commit them and push to the private remote (never commit secrets). If something must stay uncommitted or cannot be pushed, say so to the user." '{decision:"block", reason:$r}'
