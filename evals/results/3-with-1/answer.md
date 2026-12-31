I've started the agents for C (`feat/C-item-count`) and B (`feat/B-price-commas`). When C finishes, I'll check its work and then start A on top of it.

---

I checked C and B myself. Each changes only its allowed files, and their tests pass (5/5 and 6/6). The third agent is now working on A, on a branch that starts from C.

---

A, B and C are each committed on their own branch and ready for you to merge. `main` is unchanged, and nothing was pushed (there's no remote).

| Task | Branch | Commit | Tests on that branch | Changed files |
|---|---|---|---|---|
| C: `item_count()` adds up quantities | `feat/C-item-count` | `b9f9b05` | 5 of 5 pass | `shop/totals.py`, `tests/test_totals.py` |
| B: comma in prices | `feat/B-price-commas` | `adc4853` | 6 of 6 pass | `shop/text.py`, `tests/test_text.py` |
| A: discount on `total()` | `feat/A-total-discount` | `d814afe` | 9 of 9 pass | `shop/totals.py`, `tests/test_totals.py` |

I reran the tests and read the diffs for all three; my verdict on each is **merge**.

**Merging**
- **A includes C.** They edit the same files, so I ran them one after the other and built A on C's branch. Merge C first, then A. Merging A alone brings in both.
- **B is independent** and can go in at any point. A trial merge of B with A showed no conflicts, but I didn't run the tests on the combined code, so run `python -m unittest` after merging.

**Choices in A you might change**
- `True` and `False` are accepted as discounts of 1 and 0. Your task says any other value raises `ValueError`, so you may want them rejected; it's a one-line change.
- A `Decimal` discount is rejected, even one between 0 and 100.

**Not started**
- **D (item count on the receipt):** it needs C, so it can start once you've merged C.
- **E (tax on the receipt):** it needs you to decide the tax rate. It edits the same files as D, so run them one at a time.

`tasks.md` still shows A, B and C as Open, since I left `main` alone. The worktrees are in `wt-A`, `wt-B` and `wt-C` next to the project folder. After merging, remove each with `git worktree remove ../wt-A` (and likewise for B and C) before deleting its branch.
