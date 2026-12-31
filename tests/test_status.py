"""Tests for status.py. Run from the repo root: python -m unittest discover tests"""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "adam-project-manager"
SCRIPT = SKILL / "scripts" / "status.py"

HEADER = """Project code: RAG
Next number: {next_number}

| ID | Task | Phase | Done when | Depends on | Conflicts | Status |
|---|---|---|---|---|---|---|
"""


def row(task_id, depends="-", conflicts="-", status="To do", name="Task"):
    return f"| {task_id} | {name} | Build | It runs | {depends} | {conflicts} | {status} |"


def task_list(*rows, next_number="100"):
    return HEADER.format(next_number=next_number) + "\n".join(rows) + "\n"


def run(text, encoding="utf-8"):
    """Run the script the way a user does and return (exit code, output, errors)."""
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "tasks.md"
        path.write_bytes(text.encode(encoding))  # bytes, so Windows does not change line endings
        return run_on(path)


def run_on(path):
    result = subprocess.run(
        [sys.executable, "-B", str(SCRIPT), str(path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        encoding="utf-8",
    )
    return result.returncode, result.stdout, result.stderr


def section(output, title):
    """Return the lines listed under one title."""
    match = re.search(rf"^{title}: \d+\n((?:  .*\n?)*)", output, re.MULTILINE)
    return match.group(1) if match else ""


class Order(unittest.TestCase):
    def test_task_with_finished_dependency_is_ready(self):
        code, output, _ = run(task_list(row("RAG-SET-001", status="Done"), row("RAG-FEA-002", "RAG-SET-001")))
        self.assertEqual(code, 0)
        self.assertIn("1 of 2 tasks done", output)
        self.assertIn("RAG-FEA-002", section(output, "Ready to start"))

    def test_task_with_open_dependency_is_blocked(self):
        _, output, _ = run(task_list(row("RAG-SET-001"), row("RAG-FEA-002", "RAG-SET-001")))
        self.assertIn("RAG-FEA-002 Task (needs RAG-SET-001)", section(output, "Blocked"))

    def test_all_dependencies_must_be_done(self):
        rows = [row("RAG-SET-001", status="Done"), row("RAG-SET-002"), row("RAG-FEA-003", "RAG-SET-001, RAG-SET-002")]
        _, output, _ = run(task_list(*rows))
        self.assertIn("RAG-FEA-003 Task (needs RAG-SET-002)", section(output, "Blocked"))

    def test_conflict_with_running_task_blocks(self):
        rows = [row("RAG-FEA-001", conflicts="RAG-FEA-002", status="In progress"), row("RAG-FEA-002", conflicts="RAG-FEA-001")]
        _, output, _ = run(task_list(*rows))
        self.assertIn("RAG-FEA-001", section(output, "In progress"))
        self.assertIn("conflicts with RAG-FEA-001", section(output, "Blocked"))

    def test_two_ready_tasks_in_conflict_get_a_note(self):
        rows = [row("RAG-FEA-001", conflicts="RAG-FEA-002"), row("RAG-FEA-002", conflicts="RAG-FEA-001")]
        _, output, _ = run(task_list(*rows))
        self.assertIn("RAG-FEA-001 Task (not at the same time as RAG-FEA-002)", section(output, "Ready to start"))

    def test_cancelled_task_is_not_counted(self):
        _, output, _ = run(task_list(row("RAG-SET-001", status="Done"), row("RAG-SET-002", status="Cancelled")))
        self.assertIn("1 of 1 tasks done", output)


class Problems(unittest.TestCase):
    def assert_problem(self, text, expected):
        code, output, _ = run(text)
        self.assertEqual(code, 1)
        self.assertIn(expected, section(output, "Problems"))

    def test_number_used_twice(self):
        self.assert_problem(task_list(row("RAG-FEA-001"), row("RAG-BUG-001")), "number 001 is already used by RAG-FEA-001")

    def test_wrong_id_format(self):
        self.assert_problem(task_list(row("T1")), "T1: ID does not follow")

    def test_other_project_code(self):
        self.assert_problem(task_list(row("ABC-FEA-001")), "project code is not RAG")

    def test_unknown_dependency(self):
        self.assert_problem(task_list(row("RAG-FEA-001", "RAG-FEA-009")), "RAG-FEA-009, which is not in the list")

    def test_cancelled_dependency(self):
        rows = [row("RAG-SET-001", status="Cancelled"), row("RAG-FEA-002", "RAG-SET-001")]
        self.assert_problem(task_list(*rows), "RAG-SET-001, which is cancelled")

    def test_conflict_listed_on_one_side_only(self):
        rows = [row("RAG-FEA-001", conflicts="RAG-FEA-002"), row("RAG-FEA-002")]
        self.assert_problem(task_list(*rows), "is not listed on RAG-FEA-002")

    def test_dependency_loop(self):
        rows = [row("RAG-FEA-001", "RAG-FEA-002"), row("RAG-FEA-002", "RAG-FEA-001")]
        self.assert_problem(task_list(*rows), "Dependency loop: RAG-FEA-001 -> RAG-FEA-002 -> RAG-FEA-001")

    def test_next_number_already_used(self):
        self.assert_problem(task_list(row("RAG-FEA-005"), next_number="005"), "005 is already used")

    def test_unknown_status(self):
        self.assert_problem(task_list(row("RAG-FEA-001", status="Maybe")), "unknown status 'Maybe'")

    def test_missing_columns(self):
        self.assert_problem(task_list("| RAG-FEA-001 | Task | Build |"), "expected 7 columns, found 3")

    def test_missing_top_lines(self):
        text = task_list(row("RAG-FEA-001")).split("\n\n", 1)[1]
        self.assert_problem(text, "'Project code: ...' is missing")
        self.assert_problem(text, "'Next number: ...' is missing")


class Files(unittest.TestCase):
    def test_documented_example_has_no_problems(self):
        guide = (SKILL / "references" / "task-ids.md").read_text(encoding="utf-8")
        example = re.search(r"```markdown\n(.*?)```", guide, re.DOTALL).group(1)
        code, output, _ = run(example)
        self.assertEqual(code, 0, output)
        self.assertIn("1 of 4 tasks done", output)

    def test_example_project_matches_both_readmes(self):
        folder = SKILL.parent.parent / "examples" / "tool-library"
        code, output, _ = run_on(folder / "planning" / "tasks.md")
        self.assertEqual(code, 0, output)
        for readme in (folder / "README.md", folder.parent.parent / "README.md"):
            self.assertIn(output.strip(), readme.read_text(encoding="utf-8"))

    def test_missing_file(self):
        code, _, errors = run_on(Path("no-such-folder") / "tasks.md")
        self.assertEqual(code, 2)
        self.assertIn("Cannot read", errors)

    def test_file_without_a_task_table(self):
        code, _, errors = run("# Notes\n\n| Name | Age |\n|---|---|\n| A | 1 |\n")
        self.assertEqual(code, 2)
        self.assertIn("No task table found", errors)

    def test_status_with_a_date_and_name_with_a_pipe(self):
        code, output, _ = run(task_list(row("RAG-SET-001", status="Done 2027-01-31"), row("RAG-FEA-002", name=r"Read a \| b")))
        self.assertEqual(code, 0)
        self.assertIn("RAG-FEA-002 Read a | b", output)

    def test_windows_file_with_bom_and_other_letters(self):
        text = task_list(row("RAG-FEA-001", name="Café 中文")).replace("\n", "\r\n")
        code, output, _ = run(text, encoding="utf-8-sig")
        self.assertEqual(code, 0)
        self.assertIn("Café 中文", output)


if __name__ == "__main__":
    unittest.main()
