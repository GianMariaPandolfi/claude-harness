#!/bin/sh
# Stop hook: block when a recent commit in ~/.claude is more than 15 minutes newer than the dashboard state (tasks and decisions).
[ "$(jq -r '.stop_hook_active // false')" = true ] && exit 0
c=$(git -C "$HOME/.claude" log -1 --format=%ct 2>/dev/null)
t=$(stat -L -f %m "$HOME/.claude/dashboard/private/state.json" 2>/dev/null)
[ -n "$c" ] && [ -n "$t" ] && [ $((c - t)) -gt 900 ] && [ $(($(date +%s) - c)) -lt 21600 ] || exit 0
jq -n '{decision:"block",reason:"Work was committed but the dashboard state (dashboard/private/state.json) was not updated. Record the decisions the user made (each with a project: a map project or Global) update the tasks in restart order, and set the project phase and its where-we-are line, then rebuild and update the dashboard. If there were none, say so."}'
