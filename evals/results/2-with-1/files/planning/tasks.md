# Tasks: handbook helper

Project code: HBK
Next number: 013

| ID | Task | Phase | Done when | Depends on | Conflicts | Status |
|---|---|---|---|---|---|---|
| HBK-SET-001 | Set up tests and ignored files | Build | `tests/__init__.py`, a made-up sample handbook in `tests/sample.txt` and a `.gitignore` for `data/` and `*.db` are on main | - | - | To do |
| HBK-DAT-002 | Provide the handbook as text | Understand | `data/handbook.txt` is UTF-8 with a form feed between pages, and 3 spot-checked pages match the original page numbers | - | - | To do |
| HBK-TST-003 | Write 20 test questions | Understand | 20 questions with expected answer and page, some with no answer in the handbook, approved by the user | HBK-DAT-002 | - | To do |
| HBK-RND-004 | Choose the local model | Baseline | Model name, settings and measured answer time on the laptop are recorded, and the user approved any install | - | - | To do |
| HBK-DAT-005 | Split and store the handbook | Build | Tests pass: every part keeps its page number, and loading twice adds no duplicates | HBK-SET-001 | - | To do |
| HBK-FEA-006 | Search the parts | Build | Tests pass: a sample question returns the right page first, and an unrelated one returns nothing | HBK-SET-001 | HBK-FEA-007 | To do |
| HBK-FEA-007 | Answer with the model | Build | Tests with a fake model pass: answer with page, and "not found" | HBK-FEA-006, HBK-RND-004 | HBK-FEA-006 | To do |
| HBK-FEA-008 | Web page with one question box | Build | Tests with a fake answer pass: shows answer and page, "not found", and a message for an empty question | HBK-SET-001 | - | To do |
| HBK-TST-009 | Write the scoring script | Build | With a fake answer it reports pass or fail, page and seconds for each question | HBK-SET-001 | - | To do |
| HBK-FEA-010 | Connect the parts and add a start command | Build | One command starts the app, and a question about the real handbook shows an answer and page | HBK-DAT-002, HBK-DAT-005, HBK-FEA-007, HBK-FEA-008 | - | To do |
| HBK-TST-011 | Measure against the plan | Improve | At least 16 of 20 correct, unanswerable questions say so, and each answer takes under 10 seconds | HBK-TST-003, HBK-TST-009, HBK-FEA-010 | - | To do |
| HBK-DOC-012 | Write the README | Release | Following the README starts the app, and it matches what was built | HBK-TST-011 | - | To do |

## Owners

- User: HBK-DAT-002, and approval of HBK-TST-003 (an agent may draft the questions).
- One coding agent each: all other tasks.

## Shared formats (proposed)

Parallel tasks build against these. A change needs the user's yes.

- Part: `{"page": int, "text": str}`. Pages count from 1.
- `app/load.py` (HBK-DAT-005): `load_pages(path)` stays as is. Add `split_pages(pages) -> list of parts`.
- `app/store.py` (HBK-DAT-005): `save_parts(db_path, parts)` replaces what is stored. `read_parts(db_path) -> list of parts`.
- `app/answer.py` (HBK-FEA-006): `search(question, parts) -> list of parts`, best first, at most 3, empty if nothing matches.
- `app/answer.py` (HBK-FEA-007): `answer(question, parts) -> {"found": bool, "text": str, "page": int or None}`.
- `app/model.py` (HBK-FEA-007): `ask_model(prompt) -> str`. Tests replace it with a fake.
- `app/web.py` (HBK-FEA-008) and the scoring script `tests/evaluate.py` (HBK-TST-009) receive the answer function as an argument, so they run before HBK-FEA-007 exists.
- Start command (HBK-FEA-010): `app/__main__.py`.
- Questions (HBK-TST-003): `data/questions.csv` with columns `question,expected_answer,page`. Page is empty when the handbook has no answer.

## Rules for agents

- Name the folder in each command; do not change folder first (see CLAUDE.md).
- Tests: `python -m unittest discover -s <folder>/tests -t <folder>`.
- One branch and one `git worktree` per task.
- `data/` is not in git, so a new worktree does not have it. Use `tests/sample.txt`.

## Risks

| Risk | Impact | Action | Who decides |
|---|---|---|---|
| The handbook is a PDF or Word file | `load_pages` cannot read it | Convert it in HBK-DAT-002; add a task if that needs code or an install | User |
| The local model is too slow or weak | 10 seconds or 16 of 20 is missed | Measure early in HBK-RND-004 | User |
| The handbook is private | It could leak through git | Keep it in `data/`, which is ignored | User |

## Tuning limit (proposed)

If HBK-TST-011 fails, make at most 3 rounds of one change each, on the same 20 questions. Each fix gets its own task.
