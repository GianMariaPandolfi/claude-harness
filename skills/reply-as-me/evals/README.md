# Evals for reply-as-me

Invented messages in `evals.json` (format of the `skill-creator` skill). Prompts are in Italian, like real messages.
Run with `python3 run_eval.py`.

- Each case runs in a clean session, creating no Gmail drafts or events.
- Thresholds: the rule cases (4–8, 11) must all pass; on the others at least 8 expectations out of 10,
  and the user judges the style ("do I sound like me?").
- Every correction to a draft that is a general rule becomes a new case.
