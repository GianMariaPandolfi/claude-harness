#!/bin/sh
# UserPromptSubmit: add the memory index of any project the prompt is about.
# Each memory/<project>/INDEX.md starts with: <!-- keywords: regex -->
p=$(jq -r '.prompt // empty' | tr 'A-Z' 'a-z')
for i in "$HOME/.claude/projects/$(echo "$HOME" | tr / -)/memory"/*/INDEX.md; do
  k=$(sed -n '1s/^<!-- keywords: \(.*\) -->$/\1/p' "$i")
  [ -n "$k" ] && printf '%s' "$p" | grep -Eq "$k" && { echo "Project memory ($(basename "$(dirname "$i")")):"; sed 1d "$i"; }
done
exit 0
