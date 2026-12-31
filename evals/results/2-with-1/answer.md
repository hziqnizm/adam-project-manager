I split the plan into 12 tasks in `planning/tasks.md`, and up to three coding agents can work at once. I wrote no code. The status script found no problems in the list.

| Step | Coding agents | You, or waiting on you |
|---|---|---|
| 1 | `HBK-SET-001` Set up tests and ignored files<br>`HBK-RND-004` Choose the local model (any install needs your yes) | `HBK-DAT-002` Provide the handbook as text |
| 2, at the same time | `HBK-DAT-005` Split and store<br>`HBK-FEA-006` Search<br>`HBK-FEA-008` Web page | `HBK-TST-003` Approve the 20 test questions |
| 3 | `HBK-TST-009` Scoring script (can start as soon as a step 2 slot is free)<br>`HBK-FEA-007` Answer with the model | |
| 4, one at a time | `HBK-FEA-010` Connect<br>`HBK-TST-011` Measure<br>`HBK-DOC-012` README | |

- **Same file:** Search and Answer both edit `app/answer.py`, as your plan keeps them there, so they never run together.
- **Proposed by me, not in the plan:** the project code `HBK`, the shared data formats, and a limit of 3 improvement rounds. Please check these, because the parallel agents will build against the formats.
- **Handbook:** it isn't among the tracked files, and the loader only reads text with a form feed between pages. If yours is a PDF or Word file, it has to be converted first.
- **Before agents start:** `planning/tasks.md` is not committed, so agents working in separate worktrees won't see it.

What to do next:
1. Check the formats in `planning/tasks.md`, and say yes to committing it (on a branch, then merged into `main`).
2. Say yes to starting `HBK-SET-001` and `HBK-RND-004`. I'd use a fast model for the first and a strong one for the second. I'll write their prompts then.
3. Tell me what format the handbook is in.
