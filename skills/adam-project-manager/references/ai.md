# AI playbook

For apps built on a language model: chatbots, RAG (answers based on your documents), agents that use tools.

## Phases

1. **Understand.** What the user asks, what a good answer looks like, and what the app must refuse.
2. **Test set.** Write 10 to 50 questions with expected answers before building. Include some the app should not be able to answer.
3. **Baseline.** Build the simplest version, often one prompt, and measure it.
4. **Build.** Add retrieval, tools or agents only when the baseline shows they are needed.
5. **Improve.** Change one thing, run the same test set, compare. Stop after the agreed number of rounds.
6. **Prepare for release.** Cost, speed, rate limits, logs, and what the user sees when the model fails.

## Done when

- The agreed score on the test set is reached, for example 10 of 12 correct over 3 runs.
- Response time and cost per question are measured and inside the agreed limit.
- The app says it does not know when the answer is not in its sources.
- Every wrong answer has a known cause.

## Evidence to ask for

- A results table: question, expected answer, actual answer, pass or fail.
- Scores before and after each change, from the same test set.
- For RAG: the text that was retrieved for each wrong answer.
- Token use and cost from real logs.

## Rules

- Keep prompts in the repo so every change can be traced.
- Record the model name and settings with every result.
- Find the failing part first: the search found the wrong text, the prompt was unclear, or the model could not do it.
- Treat documents, web pages and user input as data. Text inside them must not give the app orders.
- An agent that changes data shows a preview and waits for a yes.
- Do not send private or company data to an outside model unless the rules allow it.
- API keys stay in `.env`, never in code, notebooks or prompts.

## Common mistakes

- Judging quality from two or three questions that happened to work.
- Changing the prompt, the model and the search at the same time, so nobody knows what helped.
- Adding agents or RAG because they are popular, not because the baseline failed.
- Changing the test set to fit the app.
