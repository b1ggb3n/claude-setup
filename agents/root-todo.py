#!/usr/bin/env python3
"""Build the root todo (~/TODO.md) from every project's State line and TODO.md.

Format of both: ~/agents/projects.md. Run by /wrap; safe to run any time.
Usage: root-todo.py [output path]   (default ~/TODO.md; "-" prints to stdout)
Project folders: globs in ~/agents/root-todo.conf; without it, every
<root>/*/PROJECT.md, where <root> is the folder named in
~/agents/projects-root.txt (default ~/projects).
"""
import glob
import os
import re
import sys
from datetime import date

HOME = os.path.expanduser("~")
CONF = os.path.join(HOME, "agents", "root-todo.conf")
ROOT_FILE = os.path.join(HOME, "agents", "projects-root.txt")


def projects_root():
    """The folder that holds the projects, INDEX.md and archive/."""
    try:
        with open(ROOT_FILE, encoding="utf-8-sig") as f:
            root = f.read().strip()
    except FileNotFoundError:
        root = ""
    return os.path.expanduser(root) if root else os.path.join(HOME, "projects")


def load_globs():
    """Project folders: one glob per line (relative to ~) in root-todo.conf."""
    default = [os.path.join(projects_root(), "*", "PROJECT.md")]
    try:
        with open(CONF) as f:
            globs = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    except FileNotFoundError:
        return default
    return globs or default
STATE_RE = re.compile(r"^State: (Active|Paused|Waiting|Done)(?: \(((?:[^()]|\([^()]*\))*)\))?, (\d{4}-\d\d-\d\d)\. ?(.*)$")
TASK_RE = re.compile(r"^- \[ \] (\d+[a-z]?)\. \*\*(.+?)\*\* \(owner: ([^)]+)\)")
NUM_RE = re.compile(r"^- \[[ xX]\] (\d+[a-z]?)\.\s")


def first_open_task(todo_path):
    """First open task; warns on stderr about open tasks the format check skips
    and about task numbers used twice (done or open)."""
    found = None
    seen = {}
    fenced = False
    try:
        with open(todo_path) as f:
            for n, line in enumerate(f, 1):
                if line.lstrip().startswith("```"):
                    fenced = not fenced
                num = None if fenced else NUM_RE.match(line)
                if num:
                    seen.setdefault(num.group(1), []).append(n)
                m = TASK_RE.match(line)
                if m:
                    found = found or m.groups()
                elif line.startswith("- [ ]"):
                    print(f"root-todo: skipped open task, not in the standard shape: "
                          f"{os.path.relpath(todo_path, HOME)}:{n}: {line.strip()[:70]}",
                          file=sys.stderr)
    except FileNotFoundError:
        pass
    for num, lines in seen.items():
        if len(lines) > 1:
            print(f"root-todo: duplicate task number {num} in "
                  f"{os.path.relpath(todo_path, HOME)}, lines {', '.join(map(str, lines))}",
                  file=sys.stderr)
    return found


def project_entry(name, state, todo_path):
    """(group, priority rank, line) for one project, or None for plain Done."""
    m = STATE_RE.match(state)
    if not m:
        return "old", 0, f"- `{name}`"
    label, reason, touched, _ = m.groups()
    if label == "Done":
        if reason and reason.startswith("live:"):
            return "live", 0, f"- `{name}`, {touched}: {reason[5:].strip()}"
        return None
    task = first_open_task(todo_path)
    if task:
        num, title, owner = task
        nxt = f"task {num}: {title} ({owner})"
    else:
        owner, nxt = "", "no open task in TODO.md"
    why = f" ({reason})" if reason else ""
    line = f"- `{name}`, {touched}{why}: {nxt}"
    if label != "Paused" and "**Priority" in state:
        rank = re.search(r"\*\*Priority (\d+)", state)
        return "priority", int(rank.group(1)) if rank else 1, line
    if label == "Waiting" and reason and "user" in reason.lower():
        return "you", 0, line
    if label == "Active" and owner.strip().lower() == "user":
        return "you", 0, line
    return label.lower(), 0, line


SECTIONS = [("Priority", "priority"), ("Waiting on you", "you"), ("Active", "active"),
            ("Waiting on something else", "waiting"), ("Paused", "paused"),
            ("Live (done, still running)", "live"), ("Not on the standard yet", "old")]


def render(groups):
    text = [f"# Root todo\n\nGenerated {date.today()} by `~/agents/root-todo.py` "
            "from each project's `State:` line and first open task. "
            "Don't edit by hand; edit the project's `PROJECT.md` or `TODO.md` and re-run.\n"]
    for title, key in SECTIONS:
        if groups.get(key):
            text.append(f"## {title}\n\n" + "\n".join(groups[key]) + "\n")
    return "\n".join(text)


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HOME, "TODO.md")
    found = []
    paths = sorted({p for g in load_globs() for p in glob.glob(os.path.join(HOME, g))})
    for path in paths:
        folder = os.path.dirname(path)
        with open(path) as f:
            state = next((l.rstrip("\n") for l in f if l.startswith("State:")), "")
        entry = project_entry(os.path.relpath(folder, HOME), state,
                              os.path.join(folder, "TODO.md"))
        if entry:
            found.append(entry)
    groups = {}
    for key, rank, line in sorted(found, key=lambda e: e[1]):
        groups.setdefault(key, []).append(line)
    result = render(groups)
    if out_path == "-":
        sys.stdout.write(result)
    else:
        with open(out_path, "w") as f:
            f.write(result)


if __name__ == "__main__":
    main()
