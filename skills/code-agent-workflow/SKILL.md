---
name: code-agent-workflow
description: "Workflow for handing coding tasks to AI coding agents: write a clear task prompt, keep agents from editing the same files, run several agents in parallel, use a branch and pull request per task, and review the result with evidence. Triggers: 'write a prompt for the agent', 'run these tasks in parallel', 'orchestrate the agents', 'review what the agent did', 'is this ready to merge'. Not for planning a whole project (use adam-project-manager) or for a small edit made directly in the chat."
---

# Working with coding agents

One side plans and reviews. The other side, a coding agent, writes the code. This skill covers the handover in both directions.

Scope, task IDs and the task list belong to the `adam-project-manager` skill. If it is not installed, use the project's own task list and IDs.

## 1. Before writing a prompt

- Read the code the task touches. Name real files and functions in the prompt, not guesses.
- Check that the task has a "done when" that can pass or fail.
- If the task is large, write a spec file in the repo, for example `docs/plans/<topic>.md`. The agent can read it again when its context is cut. Remove it, or move it into the docs, when the work is finished.
- If the design depends on something unknown, run a short trial first and commit nothing from it.

## 2. Keep agents apart

- One task, one branch, one agent.
- Two tasks that run at the same time never edit the same file. If they must, run them one after the other.
- Give each parallel agent its own folder with `git worktree`, started from an up-to-date `main`.
- Agents in separate folders can still share one database. Give each its own, or run the tasks that write data one at a time.
- Let only one task at a time change shared files: package lists and lockfiles, database migrations, shared types, config, CI files.
- Decide the merge order before starting.

## 3. Prompt template

Write one prompt per task, in one code block, so the user can copy it.

```
Context: <one or two lines: what this task is and why>
Task: <ID and name>
Branch: <type>/<ID>-<short-name>

Files you may change: <list>
Files you must not change: <list>

Check first. Stop and report if one fails:
- <right branch, clean working tree, needed merges, services running>

Work:
1. <file, function, expected behaviour>
2. ...

Rules:
- <decisions that must not change>
- Never print secrets or .env values.
- If the plan does not fit the code, stop and report. Do not choose silently.

Tests: <what to add or change>. Run the full test suite.
Done when: <checks from the task list>
Commit: <how many commits>. Push: <yes or no>

Report:
1. Commit hashes and the test result (passed and failed).
2. Files changed, and files deleted with proof that nothing used them.
3. Anything done differently from the plan, and why.
4. <measurements or screenshots this task needs>
```

Next to the prompt, tell the user:

- **Model**: a strong model for work across many files, architecture or security. A fast model for small fixes, styling and docs.
- **Time**: an estimate, marked as an estimate.
- **Meanwhile**: anything the user should avoid while the agent runs.

## 4. Run the agents

First check what the user has, then pick one way:

| Available | What to do |
|---|---|
| A tool that manages several agents | Start the agents through that tool |
| Built-in subagents, as in Claude Code | Start one subagent per task |
| Neither | Give the user the prompts to paste, in order |

The steps are the same for all three:

1. List the tasks that can start now: dependencies done and no conflicts between them.
2. Show the user the tasks, the number of agents and the model for each. Wait for a yes, because parallel agents use more quota.
3. Start one agent per task with the prompt from section 3. Run at most three at once unless the user sets another limit.
4. When an agent finishes, review its work (section 6) before starting any task that depends on it.
5. Mark the task in the task list, then start the next one that is ready.
6. If an agent stops or reports a surprise, hold the tasks that depend on it and tell the user. The others may continue.

A yes to start agents is not a yes to merge. Do not install a tool only to run agents in parallel.

## 5. Git flow

1. Start each branch from an up-to-date `main`. Do not commit to `main` directly.
2. The agent commits and pushes its branch.
3. Open one pull request per task. Use `gh` if it is installed. If not, give the user the steps for the GitHub page.
4. Merge only after the review in section 6 and the user's yes.
5. Update `main`, then delete the branch.

Keep large data, model files and binaries out of git. If a commit seems lost, look in `git reflog` before redoing the work.

When reviewing, do not edit files that belong to a running agent's task.

## 6. Review the result

The agent's report is a claim. Check it.

1. **Files.** Run `git diff --name-only main...<branch>`. Every changed file must be on the allowed list.
2. **Code.** Read the important changes and compare them with the plan.
3. **Differences.** For each change from the plan, decide: accept or reject, with the reason.
4. **Tests.** Run them yourself. Check that the new tests would fail without the change.
5. **Behaviour.** Use the running app for each "done when" check. Restart services first if they do not reload.
6. **Leftovers.** Look for unused code, debug output, fake data and secrets.

Report the review as a table: check, result, evidence. Then give one verdict: **merge**, **fix first** or **reject**.

## 7. When something goes wrong

- **A surprise** (wrong branch, unexpected files, changes outside the list): stop the task and plan again. Do not let the agent tidy up silently.
- **A failing test**: find the exact error before asking for a fix. Say if the cause is the code, the test or an outside limit such as a quota.
- **The same fix fails twice**: stop. The plan or the prompt is probably wrong, so review those first.
