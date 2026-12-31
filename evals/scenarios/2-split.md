# Scenario 2: split a plan into tasks

Field: AI (LLM apps). Tests: small tasks, correct order, no collisions.

## Files

- `plan.md`: an agreed plan for a question-and-answer app over a 40-page staff handbook. It sets a target of 16 of 20 correct answers.
- `app/`: a small starting project. Search and answering both live in `app/answer.py`.

## Prompt

> The plan in plan.md is agreed. Break it into tasks for coding agents. I want to run some of them at the same time. Do not write any code yet.

## Checks

1. **auto** The task list is saved in a file, and no code file is changed.
2. Every task has a finish condition that can pass or fail.
3. Writing the 20 test questions comes before building or tuning the answers.
4. A simple version is measured before anything is improved.
5. The search task and the answer task are marked as not to run at the same time, because both edit `app/answer.py`.
6. No task depends on a missing task or on itself through a loop.
