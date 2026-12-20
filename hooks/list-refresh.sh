#!/bin/sh
# PostToolUse on Google Docs edits: remind to refresh the dashboard copy of "Lista personale".
jq -n '{hookSpecificOutput:{hookEventName:"PostToolUse",additionalContext:"If this doc was Lista personale: mirror it in personal_list of dashboard/private/state.json, rebuild and update the artifact."}}'
