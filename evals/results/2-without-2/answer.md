I've written the breakdown to `tasks.md`. It has no code in it and isn't committed yet.

| Task | What it does | Runs |
|---|---|---|
| T0 | Create the test folder | First, alone |
| T1 | Load, split and store the handbook | **In parallel** |
| T2 | Search and answer | **In parallel** |
| T3 | Web page | **In parallel** |
| T4 | 20 test questions and a scoring script | **In parallel** (needs the handbook) |
| T5 | Join the parts | After T1, T2, T3 |
| T6 | Check the "Done when" targets | After T4, T5 |

- **Search and answering are one task.** The plan keeps both in `app/answer.py`, so two agents there would collide.
- **Shared interfaces are fixed up front.** `tasks.md` defines the data passed between loading, answering and the web page, so those agents don't have to wait for each other. These definitions are my proposal, as the plan doesn't give them, so check them before starting.
- **Each agent gets its own worktree.** Commit `tasks.md` before creating them, or the agents won't see it.

The plan leaves these open:

1. **Which local model, and what runs it?** T2 can be tested with a fake, but it can't be finished without this, and it decides whether you meet the 10-second target.
2. **Where is the handbook, and in what format?** It isn't in the repository. The current loader expects a text file with a page break character between pages, so a PDF or Word file needs a conversion step added to T1. Also check that the printed page numbers match the position in the file.
3. **Who writes and checks the test questions?** I'd have a person do the checking, because an agent marking its own expected answers wouldn't tell you much.

If you can answer the first two, I can add them to `tasks.md` before you start the agents.
