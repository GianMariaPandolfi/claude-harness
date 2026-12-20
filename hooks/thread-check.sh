#!/bin/sh
# Stop hook: block when a recent commit in ~/.claude is more than 15 minutes newer than the thread page.
[ "$(jq -r '.stop_hook_active // false')" = true ] && exit 0
c=$(git -C "$HOME/.claude" log -1 --format=%ct 2>/dev/null)
t=$(stat -L -f %m "$HOME/.claude/overview/index.html" 2>/dev/null)
[ -n "$c" ] && [ -n "$t" ] && [ $((c - t)) -gt 900 ] && [ $(($(date +%s) - c)) -lt 21600 ] || exit 0
jq -n '{decision:"block",reason:"Work was committed but the thread page (~/.claude/overview/index.html) was not updated. Add the entry, in English."}'
