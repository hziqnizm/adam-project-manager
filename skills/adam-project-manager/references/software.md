# Software playbook

For application code: web apps, APIs, internal tools, scripts that others will use.

## Phases

1. **Understand.** Who uses it, the main steps they take, and what happens when a step fails.
2. **Contracts.** Database tables, API requests and responses, and who may do what.
3. **First slice.** One small feature that works from the screen to the database. It proves the setup before more is built.
4. **Build.** One feature at a time. Each one ends tested and usable.
5. **Prepare for release.** Error messages, permissions, backups, and setup from an empty folder.
6. **Release.** Deploy, test the live version, and keep a way to go back.

## Done when

- The user can finish the main steps without help.
- Wrong input, empty data and a user without permission each show a clear result.
- All tests pass, and the new behaviour has a test.
- Another person can run the project by following the README.

## Evidence to ask for

- The test command and its result: how many passed, how many failed.
- A screenshot or an API response for each main step.
- The list of changed files, compared with the files the task was allowed to touch.
- For a bug: a test that failed before the fix and passes after it.

## Rules

- No fake or hard-coded data in the code. Test data is loaded by a separate command and can be reset.
- Secrets stay in `.env` or a secret store. `.env.example` lists the names without the values.
- Check permissions on the server, not only by hiding a button.
- Change the database through migration files, not by hand.
- Settings that may change, such as limits and provider names, go in configuration.
- Write shared logic once. If a second place needs it, move it to a shared module.
- Update the docs in the same task as the code.

## Common mistakes

- Building every screen first and connecting the data last.
- Fixing the symptom in one place when the cause affects several.
- Testing only the case where everything goes right.
- Leaving old code "just in case". Git already keeps it.
