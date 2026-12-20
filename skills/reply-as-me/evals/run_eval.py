"""Usage: python3 run_eval.py [run_name] [id ...]. Results go to a temporary folder.

Runs the cases in evals.json, each in a clean claude -p session, without connectors."""
import json, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

skill = pathlib.Path.home() / ".claude/skills/reply-as-me"
here = pathlib.Path(tempfile.gettempdir()) / "eval-reply-as-me"
here.mkdir(exist_ok=True)
out = here / (sys.argv[1] if len(sys.argv) > 1 else "run1")
only = {int(x) for x in sys.argv[2:]}
work = here / "evalcwd"
out.mkdir(exist_ok=True)
work.mkdir(exist_ok=True)


def run(case):
    cmd = [
        "claude", "-p", "Use the reply-as-me skill. " + case["prompt"],
        "--output-format", "stream-json", "--verbose",
        "--strict-mcp-config", "--no-session-persistence",
        "--tools", "Read,Bash,Skill",
        "--allowedTools", "Read", "Skill", f"Bash({skill}/calendar.sh:*)",
        "Bash(~/.claude/skills/reply-as-me/calendar.sh:*)",
        "--disallowedTools", "Read(~/.claude/skills/reply-as-me/evals/**)",
    ]
    try:
        p = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=400, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return case, "TIMEOUT", []
    text, tools = "", []
    for line in p.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "assistant":
            for b in ev["message"]["content"]:
                if b.get("type") == "tool_use":
                    i = b["input"]
                    tools.append(f'{b["name"]}: {i.get("file_path") or i.get("command") or i.get("skill")}')
        elif ev.get("type") == "result":
            text = ev.get("result", "")
    return case, text or "ERROR: " + p.stderr[-800:], tools


cases = json.loads((skill / "evals/evals.json").read_text())["evals"]
cases = [c for c in cases if not only or c["id"] in only]
with ThreadPoolExecutor(4) as ex:
    for case, text, tools in ex.map(run, cases):
        short = [t.replace(str(pathlib.Path.home()), "~") for t in tools]
        report = f'### {case["id"]} {case["name"]}\nPROMPT: {case["prompt"]}\nTOOL: {short}\nANSWER:\n{text}\n'
        (out / f'{case["id"]:02d}.md').write_text(report)
        print(report, flush=True)
