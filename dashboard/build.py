#!/usr/bin/env python3
"""Build dashboard/dist/index.html from the real files plus dashboard/state.json.

Harness inventory (skills, agents, commands, hooks, rules, memory, plugins) is read from disk
and git, so it cannot drift. Tasks, decisions and the cycle live in state.json.
"""
import json
import re
import subprocess
from datetime import date
from pathlib import Path

HOME = Path.home()
CLAUDE = HOME / ".claude"
HERE = Path(__file__).resolve().parent
# Personal inputs (tasks, decisions, memory snapshot) live on Drive, never in git.
# Locally, dashboard/private is a symlink to the Drive folder; the cloud routine copies the files in.
PRIVATE = HERE / "private"


def last_changed(path: Path) -> str:
    out = subprocess.run(
        ["git", "-C", str(CLAUDE), "log", "-1", "--format=%cs", "--", str(path)],
        capture_output=True, text=True,
    ).stdout.strip()
    if out:
        return out
    try:  # not in git (personal files live on Drive): use the file's own date
        return date.fromtimestamp(path.stat().st_mtime).isoformat()
    except OSError:
        return "unknown"


def description(path: Path) -> str:
    text = path.read_text(errors="ignore")
    m = re.search(r"^description:\s*(.+)$", text, re.M)
    if m:
        return m.group(1).strip().strip('"')
    for line in text.splitlines():
        if line.startswith("#") and not line.startswith("#!"):
            return line.lstrip("# ").strip()
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def item(path: Path, name: str, desc: str = "") -> dict:
    return {
        "name": name,
        "desc": desc or description(path),
        "path": str(path.relative_to(HOME)),
        "changed": last_changed(path),
        "text": path.read_text(errors="ignore")[:20000],
    }


def collect() -> list:
    groups = []

    skills = [
        item(p / "SKILL.md", p.name)
        for p in sorted((CLAUDE / "skills").iterdir())
        if (p / "SKILL.md").exists()
    ]
    groups.append({"title": "Skills", "hint": "Things Claude can do on request", "items": skills})

    agents = [item(p, p.stem) for p in sorted((CLAUDE / "agents").glob("*.md"))]
    groups.append({"title": "Agents", "hint": "Helpers that work on their own", "items": agents})

    # Commands are symlinks into another repo, so the cloud checkout cannot see them:
    # keep a snapshot in commands.json, refreshed on every local build.
    snapshot = PRIVATE / "commands.json"
    commands = [item(p, "/" + p.stem) for p in sorted((CLAUDE / "commands").glob("*.md")) if p.exists()]
    if commands:
        snapshot.write_text(json.dumps(commands, indent=2, ensure_ascii=False) + "\n")
    elif snapshot.exists():
        commands = json.loads(snapshot.read_text())
    groups.append({"title": "Commands", "hint": "Shortcuts you type", "items": commands})

    hook_desc = {
        "git-check.sh": "Blocks the end of a turn while any repository has uncommitted or unpushed work.",
        "language-check.sh": "Blocks the end of a turn while a tracked file is not in English.",
        "dashboard-check.sh": "Blocks the end of a turn when skills, agents, hooks or settings changed after the dashboard was last built.",
        "project-memory.sh": "Adds the memory index of the project a prompt is about.",
        "list-refresh.sh": "After a Google Doc edit, reminds to refresh the dashboard copy of the list.",
        "thread-check.sh": "Blocks the end of a turn when committed work is not in the thread page.",
        "decisions-check.sh": "Blocks the end of a turn when committed work is not in the dashboard state: decisions and tasks must be recorded, each with a project.",
    }
    hooks = [
        item(p, p.name, hook_desc.get(p.name, ""))
        for p in sorted((CLAUDE / "hooks").glob("*.sh"))
    ]
    groups.append({"title": "Hooks", "hint": "Checks that run by themselves", "items": hooks})

    # CLAUDE.md is personal (Drive, not in git): absent in the cloud checkout, so skip it there.
    rules = [item(CLAUDE / "CLAUDE.md", "CLAUDE.md", "Your global rules: language, git, thread page.")] if (CLAUDE / "CLAUDE.md").exists() else []
    groups.append({"title": "Rules", "hint": "What Claude must follow", "items": rules})

    memdir = CLAUDE / "projects" / str(HOME).replace("/", "-") / "memory"
    memory = []
    memsnap = PRIVATE / "memory.json"
    if memdir.exists() and any(memdir.rglob("*.md")):
        # Memory is split by project: root files are global, one folder per project.
        for p in sorted(memdir.rglob("*.md")):
            if p.name in ("MEMORY.md", "INDEX.md"):
                continue
            scope = p.parent.name if p.parent != memdir else "global"
            memory.append(item(p, f"{scope} / {p.stem}", description(p)))
        memsnap.write_text(json.dumps(memory, indent=2, ensure_ascii=False) + "\n")
    elif memsnap.exists():
        memory = json.loads(memsnap.read_text())
    groups.append({"title": "Memory", "hint": "What Claude remembers across sessions", "items": memory})

    settings = json.loads((CLAUDE / "settings.json").read_text())
    plugins = [
        {"name": k.split("@")[0], "desc": "Plugin from " + k.split("@")[1], "path": "settings.json", "changed": last_changed(CLAUDE / "settings.json")}
        for k, v in settings.get("enabledPlugins", {}).items() if v
    ]
    groups.append({"title": "Plugins", "hint": "Added capabilities", "items": plugins})
    return groups


def main() -> None:
    state = json.loads((PRIVATE / "state.json").read_text())
    # Every task belongs to a project of the map, or to Global when no project fits.
    known = {p["tasks"] for p in state["map"]["projects"]} | {"Global"}
    orphans = [x["title"] for x in state["tasks"] if x.get("project") not in known]
    if orphans:
        raise SystemExit("Tasks without a known project: " + "; ".join(orphans))
    bad = [m["name"] for m in state["map"]["projects"] if m.get("phase") not in range(1, 8) or not m.get("where")]
    if bad:
        raise SystemExit("Projects without a phase (1-7) and a 'where we are' line: " + "; ".join(bad))
    lost = [x["title"] for x in state["decisions"] if x.get("project") not in known]
    if lost:
        raise SystemExit("Decisions without a known project: " + "; ".join(lost))
    data = {
        "built": date.today().isoformat(),
        "harness": collect(),
        **state,
    }
    template = (HERE / "template.html").read_text()
    html = template.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False))
    out = HERE / "dist"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(html)
    n = sum(len(g["items"]) for g in data["harness"])
    print(f"built dashboard: {n} harness items -> {out / 'index.html'}")


if __name__ == "__main__":
    main()
