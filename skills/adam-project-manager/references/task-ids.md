# Tasks and task IDs

The project has one task list. Plans, prompts and branches point to it and never copy it.

## File

Default path: `planning/tasks.md`. If the project already has a place for notes, put it there.

```markdown
# Tasks: rag-demo

Project code: RAG
Next number: 005

| ID | Task | Phase | Done when | Depends on | Conflicts | Status |
|---|---|---|---|---|---|---|
| RAG-SET-001 | Start the database | Build | A test query returns a row | - | - | Done |
| RAG-FEA-002 | Load the documents | Build | Running it twice adds no duplicates | RAG-SET-001 | - | To do |
| RAG-FEA-003 | Answer a question | Build | Shows the answer and its sources | RAG-FEA-002 | RAG-BUG-004 | To do |
| RAG-BUG-004 | Fix the empty question error | Build | An empty question shows a message | RAG-SET-001 | RAG-FEA-003 | To do |
```

`scripts/status.py` reads this format. Keep the column names and the two lines at the top.

## ID format

`<PROJECT>-<TYPE>-<NNN>`, for example `RAG-FEA-002`.

- `PROJECT`: three capital letters, agreed with the user once.
- `NNN`: three digits.
- `TYPE`: one of these seven.

| Type | Use for |
|---|---|
| `SET` | Setup, config, deploy |
| `DAT` | Dataset, documents, database |
| `FEA` | New feature |
| `BUG` | Bug fix |
| `TST` | Tests, evaluation, measurement |
| `DOC` | README, report, notes |
| `RND` | Research or a trial before a decision |

## Columns

- **Done when**: a check that can pass or fail. "Works well" is not a check.
- **Depends on**: tasks that must be `Done` first. Use `-` for none. Write task IDs only; an approval goes in "Done when".
- **Conflicts**: tasks that edit the same file or data. They can run in any order, but never at the same time. List the conflict on both tasks.
- **Status**: `To do`, `In progress`, `Done` or `Cancelled`. A blocked task stays `To do`; the script works out what blocks it.

## Rules

1. All types share one number count. If `RAG-FEA-003` exists, `RAG-BUG-003` cannot.
2. Never reuse or renumber an ID. A cancelled task keeps its row.
3. To add a task: read "Next number", add the row, then raise the number. Never pick an ID from memory.
4. Split big work before giving IDs. Each small task gets its own full ID. No `003a` and no parent tasks.
5. If a task depends on a cancelled task, change the dependency or cancel it too.
6. In chat, write the ID with its name: "`RAG-FEA-002` Load the documents".
7. Risks, decisions and phases have names, not IDs.
