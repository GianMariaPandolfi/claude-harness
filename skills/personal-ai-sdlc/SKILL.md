---
name: personal-ai-sdlc
description: Use when the user explicitly invokes /personal-ai-sdlc to start or resume a project with their working method.
disable-model-invocation: true
---

# Personal AI-SDLC

Start from what exists, decide together, build in verified steps, leave everything written down.
Applies from invocation to the end of the session. The text after the command is the project or request.
Chat in Italian; everything you create is in English.

## 1. Before proposing
Read the given folder, README, rules, memory and `git log`. Resume from there: do not ask what the files already say and do not reopen decisions. Say in a few lines what exists and what is missing.

## 2. Decide together (`superpowers:brainstorming`)
- Few, numbered questions, so he can answer "1. … 2. …".
- With several routes: 2 or 3 alternatives with your recommendation, called A, B, C.
- If he does not understand a question, rephrase it with a concrete example.
- Every decision he makes is recorded at once in the dashboard state (`decisions`: date, project, title, why), under a map project or Global. Do not wait to be asked; the end-of-turn hook checks it.

## 3. Plan and trial
Design and plan written in the project. Try the plan first, tests before code; git remote and publishing come later, with his ok. For commands or prompts that must behave in a certain way, add evals.

## 4. Work on real cases
Once the tool runs, use it together **one case at a time**. Every correction of his becomes a rule in the right file at once (command, rules, criteria), so it holds for the next case too.

## 5. What not to do
- Invent facts, skills or results: what is missing is flagged and asked.
- Send, publish or press "Submit": prepare everything and stop there.
- Bend data or tests to make a check pass.

## 6. Where things live
- Code separate from personal data; **private** repositories; no personal data in code repositories.
- Project rules in `rules.md`, usage in a `README.md` enough to restart from another computer.
- Handoffs in `~/claude/<project>/`; skills and commands in `~/.claude/`.
- Repository and command names: propose them, he chooses.

## 7. Closing
"Done" only after running the check and reading the result; also say what you did not try.
Version everything in git and commit each piece of work. Update `~/.claude/overview/index.html`.
Check that the session's decisions and tasks are in the dashboard state, each with a project. Update the project's `phase` (1 to 7) and its one-line `where` in the map, and keep its open tasks in the order he would restart them: the first three are shown as "Restart here". Then rebuild and update the dashboard.
Before a `/compact` or at the end of a session: update files, criteria and memory (sent, to do, open), then commit, and push if authorised.

## Shape of answers
Italian, short and practical. Result first, then the proposed next step. If he asks "come faccio", give usage instructions.
