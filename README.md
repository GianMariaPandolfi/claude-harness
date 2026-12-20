# Claude Code harness

A personal-assistant setup for Claude Code: skills, an agent, hooks, permissions and a dashboard builder.
It is generic. Anything personal lives outside git and is linked in by symlink.

- `skills/`: reply drafting, a to-do list kept in a Google Doc, a study path, a personal AI-SDLC.
- `agents/inbox-triage.md`: triages mail and prepares drafts. Its tools are limited to reading mail and calendar and writing drafts.
- `hooks/`: checks that run by themselves: git is clean, files are in English, the dashboard is up to date, text from mail or web is checked for prompt injection, project memory is loaded only for the project at hand.
- `hooks/git/`: `pre-commit` blocks personal data and secrets (regex, then an LLM read); `pre-push` blocks pushes to public repos.
- `settings.json`: permissions (sending mail is denied, secrets are unreadable).
- `dashboard/`: builds a one-page dashboard of the setup from the files on disk.

Use it as a starting point: read each hook before you enable it, and adapt the paths and names to your setup.

License: MIT.
