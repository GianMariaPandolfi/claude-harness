---
name: study
description: Use when the user asks to study, learn or practise a technical topic, continue his learning path, or see what he still has to learn (/study, "studiamo", "fammi studiare").
---

# Study

Teach the user what he needs for his long-term goal, understanding the AI backbone (how models are trained,
served and fed with data), starting from what he already knows. Talk to him in Italian; files are in English.

The path is general. Do not bend it to one company, ad or application unless he asks for that.
It has two parts: the AI backbone, and "Projects": modules for what his active personal projects need (for example
electronics when a hardware idea becomes a project). The todo-list skill proposes them when an
idea is promoted; add a module only with his yes. Ideas that are not yet projects do not get modules.

## Files (next to this one)
- `path.md`: the modules, in order, with what "understood" means for each.
- `progress.md`: what he has done, how it went, what to do next.

His current knowledge: `progress.md` first, then his profile and skill bank (see his CLAUDE.md for where they live, read only). A skill listed there is not proof of depth: check with a question.

## Arguments
- none: continue from `progress.md`.
- `map`: show the path with the state of each module.
- a topic: a session on that topic; record it under its module, or add it to the path if he agrees.

## A session
1. Say which module and step, in one line. For a new module, ask two questions to find where he stands and skip
   what he already masters.
2. Explain from the top: the problem, then the mechanism, then the detail. One idea at a time, short, with an
   analogy to something he works with (integrations, data pipelines, AWS) when it is accurate.
3. One exercise that he runs himself. Do not write the solution before he has tried. Exercise code goes in
   `~/git/study-lab` (create it locally at the first exercise; ask before creating a remote).
4. Up to three questions that test understanding, not memory. Correct plainly what is wrong.
5. Update `progress.md` (date, module, what was done, state, next step), then commit and push `~/.claude`.

A module is `understood` only when he explains it in his own words and his exercise works; otherwise `open`.
Check facts that change quickly (tools, versions, prices) on official sources before teaching them.

## Limits
- His Mac's limits are in `progress.md`. Anything that costs money (renting a GPU, a paid course):
  state the price and wait for his yes.
- Never add a skill to the CV or the bank. If a module gives him something true to claim, propose the wording and
  let him decide.
