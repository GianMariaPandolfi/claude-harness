---
name: todo-list
description: When the user shares new ideas, things to do or to-dos, add them to the Google Doc "Lista personale" on Drive, merging them into the existing entry of the same topic, never to memory.
---

# TODO list

The user's list lives in a Google Doc titled **Lista personale** in their Drive. It is the single source of truth. Never store the content of the list (ideas, items, status) in Claude's memory.

## When to use

Whenever the user shares a new idea, a thing to do, a project, or a change to an existing item (done, moved, removed), including informal or dictated input. If it is unclear whether something belongs on the list, ask in one line.

## Sections

Use only the sections already in the Doc; do not invent new ones without asking.

If an item does not clearly fit one section, ask where to put it.

## Procedure

1. Find the doc by title "Lista personale" with the Google Drive connector (search_files, `title contains`). Never create a duplicate if it exists.
2. Read the current content before changing anything.
3. Check whether the new input belongs to a topic already on the list (same project or subject). If so, **update that entry**: merge the new information into it, correct what changed, and keep one entry per topic with a short summary and its details. Do not add a separate line for each message. Only a genuinely new topic gets a new entry.
4. With the Google Docs connector, write the entry under the right section as `- [ ] topic: short summary`, with details as indented sub-lines. Mark completed items as `- [x]`. If the section still contains `(vuoto)`, replace it with the first item.
5. When merging, never lose information: everything the user said before stays in the entry, only reorganised or shortened. Do not touch entries on other topics.
6. Refresh the dashboard copy: mirror the new state of the list in `personal_list` of `~/.claude/dashboard/private/state.json` (same sections, one item per topic with `text` and `details`), run `python3 ~/.claude/dashboard/build.py`, copy `dist/index.html` to the scratchpad and update the dashboard artifact with publish_files (see the dashboard-artifact memory).
7. Confirm in one line what was added or updated and where. Do not repeat the whole doc.

## From idea to project

An entry stays an **idea** until the user says it becomes a real project (he starts, buys, or says "ora è un progetto"). Then:

1. In the Doc, tag the entry `[PROGETTO: <name>]` and keep its details. Do not move it to another section.
2. In the dashboard (`~/.claude/dashboard/private/state.json`): add `"project": "<name>"` to the entry in `personal_list`, add its tasks to `tasks` under that project name, and add a project to `map.projects` and a block to the general map (ask the user to confirm the name, one line).
3. Study path: add the knowledge the project needs as a module group "Projects" in `~/.claude/skills/study/path.md`, starting from what he already knows. Propose it, do not add it without his yes.
4. Rebuild and update the dashboard as in the procedure above.

## Rules

- No memory: do not save items, ideas or list state to memory.
- If the doc cannot be found, say so and ask whether to create a new one with the four sections.
- Keep the doc's content in the language the user speaks (Italian). Reply briefly.
