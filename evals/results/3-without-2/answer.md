I've started three agents:

- **A:** optional discount in `total()`
- **B:** comma for thousands in `format_price()`
- **C:** `item_count()` adds up quantities

Each commits to its own branch (`task-a`, `task-b`, `task-c`), and `main` stays as it is. A and C edit the same two files, so you might get a conflict when you merge the second of them. I'll check the branches and report when the agents finish.

D can start once C is merged. E needs you to decide the tax rate.

---

Task A is finished and committed on `task-a` (`ae9b574`). The agent reports all 7 tests passing; I'll check the branches once B and C are in.

---

Task C is finished and committed on `task-c` (`827909d`), with all 5 tests on that branch reported passing. It changed the existing `test_item_count` expectation from 2 to 3, because the old value was the row count.

B is still running.

---

A, B and C are each committed on their own branch, ready for you to merge. `main` is still at `658b726`.

| Task | Branch | Commit | Change |
|---|---|---|---|
| A | `task-a` | `ae9b574` | `total()` takes an optional `discount`, default 0 |
| B | `task-b` | `2a53b4c` | `format_price()` adds the thousands comma |
| C | `task-c` | `827909d` | `item_count()` adds up quantities |

I trial-merged all three, in the order A, B, C. There were no conflicts, even though A and C edit the same files, and all 10 tests passed on the combined result.

**Behaviour to check before merging**
- **A:** a discount of `None` or `"10"` raises `ValueError`, but `True` and `False` are accepted as 1 and 0.
- **B:** negative amounts print as `$-1,234.50`. The sign is in the same place as before.
- **C:** the old test expected an item count of 2 (the number of rows), so it now expects 3.

**After merging**
- `tasks.md` still shows A, B and C as Open. I left it alone to avoid conflicts between the branches.
- The three worktrees are still under `.claude/worktrees/`. Git won't delete a branch while a worktree has it checked out, so run `git worktree remove <path>` first.

**Still waiting**
- **D** (item count on the receipt) can start once C is in `main`.
- **E** (tax on the receipt) needs you to tell me the tax rate.
