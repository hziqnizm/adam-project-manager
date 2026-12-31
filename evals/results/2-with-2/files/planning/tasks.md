# Tasks: handbook helper

Project code: HBK
Next number: 011

Plan: `plan.md`

| ID | Task | Phase | Done when | Depends on | Conflicts | Status |
|---|---|---|---|---|---|---|
| HBK-SET-001 | Set up tests and ignored files | Setup | `tests/__init__.py` exists, one test of `load_pages` passes, and git ignores `__pycache__`, `*.db` and `data/` | - | - | To do |
| HBK-RND-002 | Choose the local model | Trial | User approved any install; the chosen model answers a sample handbook prompt in under 10 seconds on the laptop; model name and settings are written under Decisions below | - | - | To do |
| HBK-TST-003 | Write 20 test questions | Test set | `tests/questions.json` has 20 questions with expected answer and page, some with no answer in the handbook, all confirmed by the user | - | - | To do |
| HBK-FEA-004 | Split and store the handbook | Build | Every part keeps its page number; saving twice adds no duplicates; tests pass | HBK-SET-001 | - | To do |
| HBK-FEA-005 | Search the parts | Build | `search` returns the matching part first on sample data; an unrelated question returns an empty list; tests pass | HBK-SET-001 | HBK-FEA-006 | To do |
| HBK-FEA-006 | Answer with the model | Build | `answer` returns text and page; with no matching part it returns `found` false; tests pass with a fake model; one real call works | HBK-RND-002, HBK-FEA-005 | HBK-FEA-005 | To do |
| HBK-FEA-007 | Build the web page | Build | One question box shows answer and page, or "not in the handbook"; an empty question and a model error show a message; tests pass with a fake `answer` | HBK-SET-001 | HBK-FEA-008 | To do |
| HBK-FEA-008 | Connect the whole app | Build | One command loads the handbook and another starts the page; a real question shows a real answer and page | HBK-FEA-004, HBK-FEA-006, HBK-FEA-007 | HBK-FEA-007 | To do |
| HBK-TST-009 | Measure against the test set | Improve | A results table for all 20 questions shows at least 16 correct, each under 10 seconds, and every no-answer question says so; at most 3 improvement rounds | HBK-TST-003, HBK-FEA-008 | - | To do |
| HBK-DOC-010 | Write the README | Release | Following the README from a fresh clone, with the handbook and model in place, runs the app | HBK-FEA-008 | - | To do |

## Contracts

Parallel tasks build against these. Change them only between tasks.

- `app/load.py`: `load_pages(path) -> list[str]` (exists). Page number is list position + 1.
- A part is `{"page": int, "text": str}`.
- `app/store.py`: `split_pages(pages) -> list[part]`, `save_parts(parts, db_path)` (replaces what is stored), `read_parts(db_path) -> list[part]`.
- `app/answer.py`: `search(question, parts) -> list[part]`, best first, empty if nothing matches.
- `app/answer.py`: `answer(question, parts) -> {"text": str, "page": int or None, "found": bool}`. `parts` is all stored parts; `answer` calls `search`.
- `app/web.py`: calls `read_parts` and `answer`.

## Files per task

| Task | May change |
|---|---|
| HBK-SET-001 | `.gitignore`, `tests/__init__.py`, `tests/test_load.py` |
| HBK-RND-002 | Decisions section of this file only; trial scripts are not committed |
| HBK-TST-003 | `tests/questions.json` |
| HBK-FEA-004 | `app/store.py`, `tests/test_store.py` |
| HBK-FEA-005 | `app/answer.py`, `tests/test_search.py` |
| HBK-FEA-006 | `app/answer.py`, `tests/test_answer.py` |
| HBK-FEA-007 | `app/web.py`, `tests/test_web.py` |
| HBK-FEA-008 | `app/__main__.py`, `app/web.py` |
| HBK-TST-009 | `tests/evaluate.py`, `planning/results.md`, `app/answer.py`, `app/store.py` |
| HBK-DOC-010 | `README.md` |

Only the planner updates task status in this file.

## Decisions

- Proposed: Python standard library only (`sqlite3`, `http.server`, `unittest`), apart from the model runtime.

## Risks

| Risk | Impact | Action | Who decides |
|---|---|---|---|
| Handbook is not in the project | HBK-TST-003 and HBK-FEA-008 cannot finish | Provide it as UTF-8 text with a form feed between pages, in `data/` | User |
| Page breaks or printed page numbers differ from list position | Wrong page shown | Check three pages by hand in HBK-FEA-008 | User |
| No local model is both fast and accurate enough on the laptop | "Done when" in the plan is missed | Time it early in HBK-RND-002 | User |
| Keyword search misses reworded questions | Fewer than 16 correct | Measure in HBK-TST-009 before changing the method | User |
