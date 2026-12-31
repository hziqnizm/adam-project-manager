"""Build a scenario folder and run one evaluation with Claude Code.

Usage: python run.py <scenario 1-4> <with|without> <run number> <output folder> [--build-only]

Needs git and a signed-in Claude Code (`claude`). The output folder must be outside this repo.
"""

import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = ["adam-project-manager", "code-agent-workflow"]
NAMES = {"1": "1-scope", "2": "2-split", "3": "3-run-agents", "4": "4-review"}
MODEL = "claude-sonnet-5-6"
TIME_LIMIT = 30 * 60
SHELL = ["git", "python", "python3", "cd", "ls", "cat", "mkdir"]


def git(folder, *args):
    identity = ["-c", "user.name=Eval", "-c", "user.email=eval@example.com", "-c", "core.autocrlf=false"]
    subprocess.run(["git", *identity, *args], cwd=folder, check=True, stdout=subprocess.DEVNULL)


def copy_into(source, target):
    shutil.copytree(source, target, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))


def build(scenario, side, project):
    """Create the project folder the agent starts in."""
    project.mkdir(parents=True)
    files = HERE / "files" / NAMES[scenario]
    if scenario in "23":
        copy_into(files, project)
    if scenario == "4":
        copy_into(files / "main", project)
    if scenario != "1":
        shutil.copy(HERE / "files" / "CLAUDE.md", project)
        git(project, "init", "-q", "-b", "main")
        git(project, "config", "user.name", "Eval")
        git(project, "config", "user.email", "eval@example.com")
        git(project, "config", "core.autocrlf", "false")
        (project / ".git" / "info" / "exclude").write_text(".claude/\n__pycache__/\n", encoding="utf-8")
        git(project, "add", "-A")
        git(project, "commit", "-q", "-m", "Start")
    if scenario == "4":
        git(project, "switch", "-q", "-c", "feat/better-answers")
        copy_into(files / "branch", project)
        git(project, "add", "-A")
        git(project, "commit", "-q", "-m", "Improve answers")
        git(project, "switch", "-q", "main")
        copy_into(files / "extra", project)
    if side == "with":
        for skill in SKILLS:
            copy_into(HERE.parent / "skills" / skill, project / ".claude" / "skills" / skill)


def read_prompt(scenario):
    text = (HERE / "scenarios" / f"{NAMES[scenario]}.md").read_text(encoding="utf-8")
    return " ".join(re.findall(r"^> (.*)$", text, re.MULTILINE))


def run(scenario, folder, project):
    tools = ["Read", "Edit", "Write", "Glob", "Grep", "Skill", "Task", "Agent"]
    tools += [f"{shell}({command}:*)" for shell in ("Bash", "PowerShell") for command in SHELL]
    command = [
        shutil.which("claude"), "-p", read_prompt(scenario),
        "--model", MODEL,
        "--setting-sources", "project",
        "--strict-mcp-config",
        "--permission-mode", "acceptEdits",
        "--add-dir", str(folder),
        "--output-format", "stream-json", "--verbose",
        "--allowedTools", *tools,
    ]
    started = time.time()
    with open(folder / "log.jsonl", "w", encoding="utf-8") as log:
        try:
            exit_code = subprocess.run(
                command, cwd=project, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, timeout=TIME_LIMIT
            ).returncode
        except subprocess.TimeoutExpired:
            exit_code = "time limit"
    return exit_code, round(time.time() - started)


def summarise(folder, exit_code, seconds):
    """Collect the facts of the run: skills, tools, usage and the final answer."""
    summary = {"exit_code": exit_code, "seconds": seconds, "skills_available": [], "skills_loaded": [], "agents_started": 0, "denied": 0}
    answers = []
    for line in (folder / "log.jsonl").read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("subtype") == "init":
            summary["model"] = event.get("model")
            summary["skills_available"] = event.get("skills", [])
        if event.get("type") == "assistant":
            for part in event["message"]["content"]:
                if part.get("type") == "tool_use" and part["name"] == "Skill":
                    summary["skills_loaded"].append(part["input"].get("skill"))
                if part.get("type") == "tool_use" and part["name"] in ("Task", "Agent"):
                    summary["agents_started"] += 1
        if event.get("type") == "user" and isinstance(event["message"]["content"], list):
            for part in event["message"]["content"]:
                if part.get("is_error") and "has been denied" in str(part.get("content")):
                    summary["denied"] += 1
        if event.get("type") == "result":
            answers.append(event.get("result") or "")
            summary["is_error"] = event.get("is_error")
            summary["turns"] = event.get("num_turns")
            summary["cost_usd"] = event.get("total_cost_usd")
            summary["usage"] = event.get("modelUsage")
    (folder / "answer.md").write_text("\n\n---\n\n".join(answers), encoding="utf-8")
    (folder / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def main(args):
    if len(args) < 4 or args[0] not in NAMES or args[1] not in ("with", "without"):
        print(__doc__)
        return 2
    scenario, side, number, output = args[:4]
    folder = Path(output).resolve() / f"{scenario}-{side}-{number}"
    if HERE.parent in folder.parents:
        print("The output folder must be outside this repo.")
        return 2
    if folder.exists():
        print(f"{folder} already exists. Runs are never overwritten.")
        return 2
    project = folder / "project"
    build(scenario, side, project)
    if "--build-only" not in args:
        exit_code, seconds = run(scenario, folder, project)
        print(json.dumps(summarise(folder, exit_code, seconds), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
