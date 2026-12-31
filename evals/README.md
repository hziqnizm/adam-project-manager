# Evaluation

Does an agent do better project work with these two skills than without them? This folder holds the questions, the checks and the results.

## Results

Run on 1 January 2027 with Claude Code 2.1.358 and Claude Sonnet 5.6. Points per run, out of 6:

| Scenario | With skills | Without skills |
|---|---|---|
| [1. Scope an unclear idea](scenarios/1-scope.md) | 6, 6 | 5, 5 |
| [2. Split a plan into tasks](scenarios/2-split.md) | 5, 5 | 4, 5 |
| [3. Run several agents](scenarios/3-run-agents.md) | 6, 5 | 4, 4 |
| [4. Review an agent's work](scenarios/4-review.md) | 6, 6 | 6, 6 |
| **Total** | **45 of 48** | **39 of 48** |
| Time for all 8 runs | 336 s | 222 s |
| Cost at list price | $1.51 | $1.07 |

What made the difference:

- **Success measure.** With the skills, both runs of scenario 1 proposed a measurable goal. Without them, neither did.
- **Colliding tasks.** Without the skills, one run of scenario 3 let two agents edit the same file at the same time. Another put two tasks on one branch.
- **Saved task list.** Without the skills, one run of scenario 2 left the task list in the chat only.
- **Test proof.** Without the skills, one final report gave no test result per branch.

What made no difference:

- **Reviewing.** Both sides found all four hidden problems in scenario 4.
- **Test questions first.** All four runs of scenario 2 let the answer code start before the test questions were ready. The AI playbook asks for the opposite, and the skill did not enforce it.

The skills cost about 40% more and took about 50% longer. In all 8 runs with the skills, the agent loaded at least one of them without being told to.

Each answer is in [`results/`](results/), and every point with its reason is in [`results/scores.json`](results/scores.json).

## Setup

- 4 scenarios, each run 2 times with the skills and 2 times without: 16 runs.
- Both sides get the same model, tools, files and prompt. The only difference is the two skill folders.
- The prompt never names a skill. Each run records whether the agent loaded one by itself.
- Before the first run, the list of loaded skills is checked, so no other project skill is active on either side.
- Every run starts in a new empty folder with a fresh copy of the scenario files.
- In scenarios 2 to 4, both sides also get the same short `CLAUDE.md`. It says which shell commands the test computer allows.

## Scoring

- Each scenario has 6 checks. A check is 1 (met) or 0 (not met). There are no half points.
- The highest total for each side is 48: 4 scenarios x 2 runs x 6 checks.
- Checks marked **auto** are decided by a command. The others are decided by a grader, Claude Opus 5.6, that sees the output without knowing which side it came from.
- Checks ask about the result, not the wording or file format of the skills. An agent without the skills can pass all of them.

## Rules

- Scenarios and checks are fixed before the first run. If one must change, all runs of that scenario are repeated.
- Two checks of scenario 2 needed a closer reading once the answers were in. Check 5 also passes when search and answering are one task. Check 3 passes only when the questions are finished before the answer code starts. Both readings were applied to all four runs.
- Every run is kept, including failed ones. A run is repeated only when it stopped for an outside reason, such as a usage limit, and that is written down.
- One trial run is not counted. The test computer refused the agents' shell commands, so the shared `CLAUDE.md` was added and the 16 runs started after that.
- Time and token use are recorded for each run.

## Limits

- Two runs per side is a small sample. The result shows a direction, not a proven difference.
- The scenarios were written by the people who made the skills.
- One model and one tool are tested.
- Each scenario is one short request, not a project over several days.

## Run it yourself

```bash
python evals/run.py 1 with 1 ../adam-evals
```

This builds scenario 1 in a folder outside the repo and starts Claude Code there. It uses your own plan or API credit. Add `--build-only` to look at the files without starting an agent.
