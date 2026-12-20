#!/bin/sh
# Stop hook: if skills, agents, hooks or settings changed after the dashboard was last built, ask Claude to rebuild and update it.
input=$(cat)
[ "$(printf '%s' "$input" | jq -r '.stop_hook_active // false')" = "true" ] && exit 0

cd "$HOME/.claude" || exit 0
dist=dashboard/dist/index.html
changed=""
if [ ! -f "$dist" ]; then
  changed="dashboard never built"
else
  changed=$(find skills agents hooks -not -path 'skills/synced/*' \( -name 'SKILL.md' -o -name '*.md' -path 'agents/*' -o -name '*.sh' \) -newer "$dist" 2>/dev/null | head -5 | tr '\n' ' ')
  [ settings.json -nt "$dist" ] && changed="$changed settings.json"
fi

[ -z "$(printf '%s' "$changed" | tr -d ' ')" ] && exit 0
jq -n --arg c "$changed" '{decision:"block", reason:("Harness changed after the dashboard was last built: " + $c + ". Run ~/.claude/dashboard/build.py and update the dashboard artifact (see the assistant-dashboard memory), or say why it is not needed.")}'
