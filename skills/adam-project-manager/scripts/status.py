"""Show what is next, what is blocked and what is wrong in a tasks.md file.

Usage: python status.py [path to tasks.md]     (default: planning/tasks.md)

The file format is described in references/task-ids.md.
Exit code: 0 = list is fine, 1 = the list has problems, 2 = file cannot be read.
Needs Python 3.8 or newer. No other packages.
"""

import re
import sys
from pathlib import Path

COLUMNS = ["id", "task", "phase", "done when", "depends on", "conflicts", "status"]
STATUSES = ["To do", "In progress", "Done", "Cancelled"]
ID_FORMAT = re.compile(r"([A-Z]{3})-(SET|DAT|FEA|BUG|TST|DOC|RND)-(\d{3})")


def split_row(line):
    """Split a table row into cells. A pipe written as \\| is part of the text."""
    cells = re.split(r"(?<!\\)\|", line.strip())
    return [cell.strip().replace("\\|", "|") for cell in cells[1:-1]]


def split_ids(cell):
    return [] if cell in ("", "-") else [part.strip() for part in cell.split(",")]


def read_status(cell):
    """Return the known status a cell starts with, so 'Done 2027-01-31' works."""
    for status in STATUSES:
        if re.match(re.escape(status) + r"\b", cell, re.IGNORECASE):
            return status
    return None


def parse(text):
    """Return (tasks, project code, next number, problems)."""
    tasks, problems, in_table = [], [], False
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.lstrip().startswith("|"):
            in_table = False
            continue
        cells = split_row(line)
        if [cell.lower() for cell in cells] == COLUMNS:
            in_table = True
            continue
        if not in_table or all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            continue
        if len(cells) != len(COLUMNS):
            problems.append(f"Line {number}: expected {len(COLUMNS)} columns, found {len(cells)}")
            continue
        task = dict(zip(COLUMNS, cells))
        task["depends on"] = split_ids(task["depends on"])
        task["conflicts"] = split_ids(task["conflicts"])
        status = read_status(task["status"])
        if status is None:
            problems.append(f"{task['id']}: unknown status '{task['status']}'")
        task["status"] = status
        tasks.append(task)

    code = re.search(r"^Project code:\s*(\S+)", text, re.MULTILINE)
    next_number = re.search(r"^Next number:\s*(\d+)", text, re.MULTILINE)
    return (
        tasks,
        code.group(1) if code else None,
        int(next_number.group(1)) if next_number else None,
        problems,
    )


def find_loop(by_id):
    """Return the IDs of one dependency loop, or an empty list."""
    finished = set()

    def visit(task_id, path):
        if task_id in path:
            return path[path.index(task_id):] + [task_id]
        if task_id in finished or task_id not in by_id:
            return []
        for needed in by_id[task_id]["depends on"]:
            loop = visit(needed, path + [task_id])
            if loop:
                return loop
        finished.add(task_id)
        return []

    for task_id in by_id:
        loop = visit(task_id, [])
        if loop:
            return loop
    return []


def check(tasks, code, next_number):
    """Return the problems in the list."""
    problems, first_with_number = [], {}
    by_id = {task["id"]: task for task in tasks}
    if code is None:
        problems.append("The line 'Project code: ...' is missing")
    if next_number is None:
        problems.append("The line 'Next number: ...' is missing")

    for task in tasks:
        task_id = task["id"]
        match = ID_FORMAT.fullmatch(task_id)
        if not match:
            problems.append(f"{task_id}: ID does not follow PROJECT-TYPE-NNN")
        else:
            if code and match.group(1) != code:
                problems.append(f"{task_id}: project code is not {code}")
            number = match.group(3)
            if number in first_with_number:
                problems.append(f"{task_id}: number {number} is already used by {first_with_number[number]}")
            first_with_number.setdefault(number, task_id)

        for needed in task["depends on"]:
            if needed not in by_id:
                problems.append(f"{task_id}: depends on {needed}, which is not in the list")
            elif by_id[needed]["status"] == "Cancelled" and task["status"] in ("To do", "In progress"):
                problems.append(f"{task_id}: depends on {needed}, which is cancelled")
        for other in task["conflicts"]:
            if other not in by_id:
                problems.append(f"{task_id}: conflicts with {other}, which is not in the list")
            elif task_id not in by_id[other]["conflicts"]:
                problems.append(f"{task_id}: conflict with {other} is not listed on {other}")

    highest = max((int(number) for number in first_with_number), default=0)
    if next_number is not None and next_number <= highest:
        problems.append(f"'Next number' is {next_number:03d}, but {highest:03d} is already used")
    loop = find_loop(by_id)
    if loop:
        problems.append("Dependency loop: " + " -> ".join(loop))
    return problems


def sort_open_tasks(tasks):
    """Return (ready, blocked). Each entry is a task and a list of reasons or notes."""
    status = {task["id"]: task["status"] for task in tasks}
    open_tasks = [task for task in tasks if task["status"] == "To do"]
    ready, blocked = [], []
    for task in open_tasks:
        reasons = [f"needs {i}" for i in task["depends on"] if status.get(i) != "Done"]
        reasons += [f"conflicts with {i}, in progress" for i in task["conflicts"] if status.get(i) == "In progress"]
        (blocked if reasons else ready).append((task, reasons))

    ready_ids = {task["id"] for task, _ in ready}
    ready = [
        (task, [f"not at the same time as {i}" for i in task["conflicts"] if i in ready_ids])
        for task, _ in ready
    ]
    return ready, blocked


def report(tasks, problems):
    count = {status: sum(task["status"] == status for task in tasks) for status in STATUSES}
    active = len(tasks) - count["Cancelled"]
    ready, blocked = sort_open_tasks(tasks)
    running = [(task, []) for task in tasks if task["status"] == "In progress"]

    lines = [f"{count['Done']} of {active} tasks done"]
    for title, group in (("In progress", running), ("Ready to start", ready), ("Blocked", blocked)):
        lines += ["", f"{title}: {len(group)}"]
        for task, notes in group:
            lines.append(f"  {task['id']} {task['task']}" + (f" ({'; '.join(notes)})" if notes else ""))
    lines += ["", f"Problems: {len(problems)}"]
    lines += [f"  {problem}" for problem in problems]
    return "\n".join(lines)


def main(args):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    path = Path(args[0]) if args else Path("planning/tasks.md")
    try:
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        print(f"Cannot read {path}: {error}", file=sys.stderr)
        return 2

    tasks, code, next_number, problems = parse(text)
    if not tasks and not problems:
        print(f"No task table found in {path}. See references/task-ids.md for the format.", file=sys.stderr)
        return 2
    problems += check(tasks, code, next_number)
    print(report(tasks, problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
