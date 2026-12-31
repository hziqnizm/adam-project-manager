<h1 align="center">
  <img src="docs/images/banner.png" alt="Adam: a project manager for your coding agents. A task graph shows finished, running, ready and waiting tasks.">
</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Agent_Skills-SKILL.md-2B45E8" alt="Agent Skills format">
  <img src="https://img.shields.io/badge/Tested_with-Claude_Code-2B45E8" alt="Tested with Claude Code">
  <img src="https://img.shields.io/badge/Python-3.8+-2B45E8" alt="Python 3.8 or newer">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2B45E8" alt="MIT license"></a>
</p>

A coding agent is quick to write code. It is less careful about agreeing on the scope first, or about two agents editing the same file.

Adam is a pair of skills that adds this project manager role to your agent. It is made for people who build software and AI apps alone and let agents write much of the code.

| Skill | What it does |
|---|---|
| [`adam-project-manager`](skills/adam-project-manager/SKILL.md) | Agrees on the scope, splits the work into tasks, tracks what is next and what is blocked |
| [`code-agent-workflow`](skills/code-agent-workflow/SKILL.md) | Writes the prompt for each agent, runs agents in parallel, reviews their work before you merge |

## How it works

![Four steps: scope, tasks, agents, review. The user approves the plan, the start of the agents and the merge.](docs/images/how-it-works.png)

You stay in charge. Adam recommends and checks. You decide on the direction, the cost and anything that is hard to undo.

## Install

You need [Claude Code](https://code.claude.com/docs) and Git. The status script also needs Python 3.8 or newer, with no extra packages.

**Mac and Linux**

```bash
git clone https://github.com/hziqnizm/adam-project-manager.git
mkdir -p ~/.claude/skills
cp -r adam-project-manager/skills/* ~/.claude/skills/
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/hziqnizm/adam-project-manager.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force adam-project-manager\skills\* "$HOME\.claude\skills\"
```

This installs the skills for all your projects. For one project only, copy them into `.claude/skills/` inside that project.

## Use

Talk to your agent as usual. The skills load when the request fits.

| Say | You get |
|---|---|
| "Help me start a booking app for my club" | Questions about the scope, then a plan to approve |
| "Break the plan into tasks" | `tasks.md`, with a check, dependencies and conflicts for each task |
| "What is next?" | The tasks that can start now, and what blocks the others |
| "Run the ready tasks with agents" | One agent per task, each on its own branch |
| "The agent says it is done. Can I merge?" | A review with evidence: merge, fix first or reject |

If your tool cannot start agents, Adam gives you the prompts to paste instead.

## Example

[`examples/tool-library`](examples/tool-library/README.md) is a made-up project in the middle of its work. The status script reads its task list without using the model:

```text
3 of 10 tasks done

In progress: 1
  TLB-FEA-004 Borrow a tool

Ready to start: 3
  TLB-FEA-006 Late list
  TLB-FEA-008 Volunteer login
  TLB-BUG-011 Long tool names break the list on a phone

Blocked: 3
  TLB-FEA-005 Return a tool (conflicts with TLB-FEA-004, in progress)
  TLB-TST-009 Time the lending steps with a volunteer (needs TLB-FEA-004; needs TLB-FEA-005)
  TLB-DOC-010 README for volunteers (needs TLB-FEA-008)

Problems: 0
```

It also finds mistakes in the list, such as a number used twice or two tasks that wait for each other.

## Does it help?

I ran four project tasks with and without the skills, two times each, on Claude Sonnet 5.6. Each run was scored on six yes-or-no checks.

| Task for the agent | With skills | Without skills |
|---|---|---|
| Scope an unclear idea | 12 of 12 | 10 of 12 |
| Split a plan into tasks | 10 of 12 | 9 of 12 |
| Run several agents | 11 of 12 | 8 of 12 |
| Review an agent's work | 12 of 12 | 12 of 12 |
| **Total** | **45 of 48** | **39 of 48** |

The largest gain was in running agents in parallel. For reviewing, the model did just as well without the skills. Runs with the skills cost about 40% more and took about 50% longer.

This is a small test that I designed myself, so read it as a direction and not as proof. The [evaluation folder](evals/README.md) has the method, the limits, every answer and every score.

## Limits

- The playbooks cover software development and AI apps. Other fields get only the general rules.
- Tested with Claude Code. Starting agents through other tools is described in the skill but not tested.
- The status script reads the English column names shown in [`task-ids.md`](skills/adam-project-manager/references/task-ids.md).

## Repository

```text
skills/     the two skills
examples/   planning files of a made-up project
evals/      scenarios, answers and scores
tests/      tests for the status script: python -m unittest discover tests
```

[CCPM](https://github.com/automazeio/ccpm) gave me the idea of keeping a script for status checks and marking tasks that conflict. If you want your tasks as GitHub Issues, look there.

## License

[MIT](LICENSE)
