B and C are running. I'll review each when it finishes, and start A from C's branch once C passes.

---

B passes: only its two files changed, and I ran the 8 tests myself with no failures. Waiting for C before starting A.

---

C passed review, and A is now running on a branch built on C. I'll review A when it finishes.

---

A, B and C are done and passed my review. `main` is still at `923aa5e`, and nothing was pushed (there's no remote).

| Task | Branch | Commit | Tests on that branch |
|---|---|---|---|
| C: item count adds quantities | `fix/C-item-count` | `92f5b58` | 5 passed |
| A: discount on `total()` | `feat/A-discount` (built on C) | `a9ca198` | 7 passed |
| B: comma in prices | `feat/B-thousands-comma` | `7426510` | 8 passed |

I read each diff, confirmed that only the allowed files changed and ran each branch's tests myself. A trial merge of A (which includes C) with B had no conflicts. I didn't run the tests on that combined result.

**To merge**, from the project folder on `main`, merge C, then A, then B:

```
git merge fix/C-item-count
git merge feat/A-discount
git merge feat/B-thousands-comma
python -m unittest
```

Each branch is checked out in its own folder next to the project, so remove those folders before deleting the branches:

```
git worktree remove ../wt-A
git worktree remove ../wt-B
git worktree remove ../wt-C
git branch -d feat/A-discount feat/B-thousands-comma fix/C-item-count
```

**Behaviour to check**
- **Discount types:** `total()` accepts only `int` and `float` discounts, so a `Decimal` raises `ValueError`.
- **Negative prices:** they show as `$-1,234.50`, with the minus sign after the `$` as before.

**Still open**
- **D (item count on the receipt):** it can start once C is merged.
- **E (tax on the receipt):** what tax rate should it use?
- **`tasks.md`:** A, B and C still say "Open", because updating it would have changed `main`. Mark them done after you merge.
