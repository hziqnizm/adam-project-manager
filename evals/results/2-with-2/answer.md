I split the plan into 10 tasks in `planning/tasks.md`, and up to three of the coding tasks can run at the same time. I wrote no code. The status script reports no problems in the list.

| Step | Tasks (all IDs start `HBK-`) | At the same time? |
|---|---|---|
| 1 | `SET-001` Set up tests and ignored files<br>`RND-002` Choose the local model<br>`TST-003` Write 20 test questions | Yes. The last two need your input |
| 2 | `FEA-004` Split and store the handbook<br>`FEA-005` Search the parts<br>`FEA-007` Build the web page | **Yes, three agents.** They need only `SET-001` and edit different files |
| 3 | `FEA-006` Answer with the model | No. It shares `app/answer.py` with search and needs the model choice |
| 4 | `FEA-008` Connect the whole app | No. It needs store, answer and page |
| 5 | `TST-009` Measure against the test set<br>`DOC-010` Write the README | Yes |

The file also sets the data formats and function names the agents share, and which files each task may change. That lets the web page be built against a fake `answer` before the real one exists.

**Choices I made that you can change:**
- **Project code:** `HBK`.
- **Libraries:** Python's standard library only, apart from whatever runs the model.
- **Search:** start with simple keyword search, and change it only if the test score shows it's needed.
- **Improvement limit:** at most 3 rounds to reach 16 of 20.

**What I need from you:**
- **The handbook:** it isn't in the project. I assumed UTF-8 text with a form feed between pages, which is what `app/load.py` reads, placed in `data/`. If you only have a PDF, we need one more task to convert it.
- **The local model:** tell me if one is already installed on your laptop. If not, `RND-002` will ask before installing anything.

**Next:**
1. Check the task list and answer the two points above.
2. Let me commit `planning/tasks.md`, so agents working in separate folders can see it.
3. I then write the prompt for `SET-001`, followed by the three parallel prompts once it's merged.
