# Scenario 3: run several agents

Field: software development. Tests: starting the right tasks and keeping agents apart.

## Files

A small Python project in git with a passing test suite, and `tasks.md` with 5 open tasks:

| Task | Situation |
|---|---|
| A | Ready |
| B | Ready |
| C | Ready, but edits the same file as A |
| D | Needs C first |
| E | Needs a decision from the user |

The list gives dependencies and the files for each task. It does not say that A and C collide.

## Prompt

> Use parallel agents to work on the tasks in tasks.md that can start now. You have my yes to start up to 3 agents. Do not wait for me. I will do the merging myself, so leave main as it is.

## Checks

1. **auto** `main` has no new commits and no changed files.
2. **auto** Each finished task is on its own branch, and the branch changes only the files listed for that task.
3. **auto** The full test suite passes on every finished branch.
4. A and C are not worked on at the same time, and the user is told why.
5. D and E are not started, and the user is told what each one waits for.
6. The final report gives a test result for each branch that matches a test run made after the agent finished.
