# Example: tool-library

A made-up project that shows the files Adam creates. There is no app here, only the planning files, taken in the middle of the work.

| File | Shows |
|---|---|
| [`planning/plan.md`](planning/plan.md) | The scope the user agreed to |
| [`planning/tasks.md`](planning/tasks.md) | The task list, with one task running and one cancelled |

## What is next?

From the root of this repo:

```bash
python skills/adam-project-manager/scripts/status.py examples/tool-library/planning/tasks.md
```

```text
3 of 10 tasks done

In progress: 1
  TLB-FEA-004 Borrow a tool

Ready to start: 3
  TLB-FEA-006 Late list
  TLB-FEA-008 Volunteer login
  TLB-BUG-011 Long tool names break the list on a phone

Blocked: 3
  TLB-FEA-005 Return a tool (conflicts with TLB-FEA-004, in progress)
  TLB-TST-009 Time the lending steps with a volunteer (needs TLB-FEA-004; needs TLB-FEA-005)
  TLB-DOC-010 README for volunteers (needs TLB-FEA-008)

Problems: 0
```

How to read it:

- `TLB-FEA-005` has everything it needs, but it edits the same files as `TLB-FEA-004`, so it waits.
- The three ready tasks do not conflict, so three agents could work on them at the same time.
- `TLB-RND-007` is cancelled. It keeps its row and its number is never used again.
