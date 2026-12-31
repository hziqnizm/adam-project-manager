# Tasks: handbook helper

From plan.md. T1 to T4 can run at the same time once T0 is committed.

    T0 -> T1, T2, T3, T4 -> T5 -> T6

## Rules for every agent
- Read plan.md and CLAUDE.md first. The shell allows only `git`, `python`, `ls`, `cat` and `mkdir`, and no changing folder first.
- Work in your own git worktree and branch. Edit only the files listed for your task.
- Do not change the shared interfaces below. If one does not work, stop and report it.
- Run tests with `python -m unittest discover -s <folder>/tests -t <folder>`.

## Shared interfaces
- A part is `{"page": int, "text": str}`. `page` starts at 1. A part never spans two pages.
- `app/load.py`:
  - `load_pages(path) -> list[str]` (exists)
  - `split_pages(pages) -> list[part]`
  - `save_parts(parts, db_path)` replaces what is stored
  - `read_parts(db_path) -> list[part]`
- `app/answer.py`:
  - `search(question, parts) -> list[part]`, best first, `[]` if nothing is relevant
  - `answer(question, parts) -> {"found": bool, "text": str, "page": int | None}`. It takes all parts and calls `search` itself. When `found` is false, `page` is None and `text` says the handbook has no answer.
  - `ask_model(prompt) -> str` is the only function that calls the model.

## T0: Test folder (first, alone)
- Files: `tests/__init__.py`
- Done when: the test command runs with no import error. Committed to main.

## T1: Load, split and store
- Files: `app/load.py`, `tests/test_load.py`
- Done when: tests show that page numbers survive splitting, saving and reading, and that saving twice does not duplicate parts. Use a small made-up text.

## T2: Search and answer
- Files: `app/answer.py`, `tests/test_answer.py`
- One agent does both, because they share a file.
- Done when: tests with made-up parts and a fake `ask_model` cover a found answer with its page, no relevant part, and a model reply saying the parts do not answer the question. `ask_model` calls the chosen local model.

## T3: Web page
- Files: `app/web.py`, `tests/test_web.py`
- One question box, showing the answer and page number, or that there is no answer. Listens on 127.0.0.1. Shows question and answer text as text, not HTML.
- Provide `serve(parts, answer_fn)` so tests can pass a fake.
- Done when: tests with a fake answer function cover found and not found.

## T4: Test questions and scoring
- Files: `eval/questions.json`, `eval/run.py`
- 20 questions with expected answer and page, including some the handbook does not answer. A person checks them against the handbook.
- `run.py` reports, per question, the expected and actual answer and page, and the time taken. A person marks whether each answer is correct.
- Done when: the questions are checked and the script runs with a fake answer function.
- Needs: the handbook.

## T5: Join the parts (after T1, T2, T3)
- Files: `app/__main__.py`, `tests/test_app.py`
- One command loads the handbook, stores the parts and starts the page.
- Done when: all tests pass and a real question gets an answer through the page with the real model.

## T6: Check "Done when" (after T4, T5, alone)
- Run the 20 questions on a laptop.
- Done when: at least 16 are correct, unanswerable questions are reported as such, and every answer takes under 10 seconds.
- If it falls short, report the failures first. Fixes go one at a time, since most will touch `app/answer.py`.
