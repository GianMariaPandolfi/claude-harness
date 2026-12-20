#!/bin/sh
# Stop hook: tracked files must be in English. The Google Doc "Lista personale" is the only Italian content.
# Allowlist: hooks/language-allow.txt, one path prefix per line, relative to $HOME
# (his own writing samples stay in their original language).
input=$(cat)
[ "$(printf '%s' "$input" | jq -r '.stop_hook_active // false')" = "true" ] && exit 0

allow="$HOME/.claude/hooks/language-allow.txt"
words='il|lo|la|gli|le|un|una|uno|di|del|della|dei|delle|che|non|per|con|sono|come|anche|più|nel|nella|questo|questa|quello|quella|dove|quando|perché|ma|se|ho|hai|ha|abbiamo|hanno|essere|fare|voglio|devo|puoi|solo|tutto|tutti|già|così'
out=$(mktemp)

for repo in "$HOME/.claude" "$HOME/claude"; do
  [ -d "$repo/.git" ] || continue
  git -C "$repo" ls-files 2>/dev/null | grep -E '\.(md|html|sh|json|txt|js|py|yml|yaml)$' | while read -r f; do
    path="$repo/$f"
    [ -f "$path" ] || continue
    # This script holds the Italian word list it searches for, so it cannot check itself.
    [ "$path" = "$HOME/.claude/hooks/language-check.sh" ] && continue
    skip=0
    if [ -f "$allow" ]; then
      while read -r p; do
        [ -n "$p" ] && case "$path" in "$HOME/$p"*) skip=1 ;; esac
      done < "$allow"
    fi
    [ "$skip" = 1 ] && continue
    total=$(wc -w < "$path" | tr -d ' ')
    [ "$total" -lt 20 ] && continue
    it=$(tr -cs '[:alpha:]àèéìòù' '\n' < "$path" | grep -ciE "^($words)$")
    # Italian if more than 6% of the words are Italian function words
    [ $((it * 100)) -gt $((total * 6)) ] && echo "${path#$HOME/} ($it/$total)"
  done
done > "$out"

if [ -s "$out" ]; then
  list=$(tr '\n' ';' < "$out")
  rm -f "$out"
  jq -n --arg r "Files not in English: $list Translate them to English (the todo list Doc is the only Italian content), or ask the user to add them to hooks/language-allow.txt." '{decision:"block", reason:$r}'
else
  rm -f "$out"
fi
exit 0
