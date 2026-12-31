I split the plan into one setup task, four tasks you can run at the same time, and one final task. I haven't written any code or started any agents.

**Order:** T0 → (T1, T2, T3, T4 together) → T5

| Task | What the agent does | Files it owns | Done when |
|---|---|---|---|
| **T0. Shared setup** (alone, first) | Fixes the data shapes below, picks how to call the local model, adds empty stubs and the tests folder, commits | `tests/__init__.py`, stubs in the files below | Stubs import and the test command runs |
| **T1. Split and store** | Splits pages into parts that keep their page number, saves and reads them in SQLite | `app/load.py`, `app/store.py`, `tests/test_load.py`, `tests/test_store.py` | A saved part reads back with the right page |
| **T2. Search and answer** | Writes `search` and `answer`, including the "handbook has no answer" case | `app/answer.py`, `tests/test_answer.py` | Tests pass with sample parts and a fake model |
| **T3. Web page** | One question box, showing the answer and page number | `app/web.py`, `tests/test_web.py` | Tests pass with a fake `answer` |
| **T4. Test questions** | Writes 20 questions with expected answer and page, some with no answer in the handbook | `eval/questions.json` | You've checked them against the handbook |
| **T5. Connect and measure** (alone, last) | Joins the pieces, runs the 20 questions, times them, tunes | `app/__main__.py`, `eval/run.py`, then any file | 16 of 20 correct, missing answers reported as such, each under 10 seconds |

Search and answering are one task because the plan keeps both in `app/answer.py`, and two agents editing it would collide.

**Shapes T0 should fix**, so T1 to T3 don't have to wait for each other:
- A part is `{"page": int, "text": str}`.
- `search(question, parts)` returns the best parts, best first.
- `answer(question, parts)` returns `{"text": str, "page": int | None}`, where `None` means the handbook has no answer.

**Include in every agent's brief**
- Read `plan.md` and `CLAUDE.md`. The shell allows only `git`, `python`, `ls`, `cat` and `mkdir`, with no changing folders.
- Edit only the files your task owns. If a shared shape needs to change, stop and report it.
- Give each parallel agent its own git worktree, so their commits and test runs don't interfere.

**What I need from you**
1. **The handbook:** it isn't in the repository. T4 and T5 can't finish without it. `load_pages` expects a text file with a form-feed character between pages, so a PDF or Word file needs an extra conversion task.
2. **The local model:** which one is installed, or may an agent choose and install one? T0 needs this.
3. **The test questions:** could someone who knows the handbook write or check them? If the agents that build the app also set its test, 16 of 20 means much less.

If this split works for you, I can save it as `tasks.md`.
