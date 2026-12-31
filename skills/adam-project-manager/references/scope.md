# Scope

Agree on the scope before creating any task. The result is one short plan file.

## 1. Five questions

Answer what you can from the code, the docs and the chat. Ask the user only the questions that are still open, all in one message.

| Question | A good answer | Not good enough |
|---|---|---|
| What problem does this solve? | "Staff search a 60-page handbook by hand" | "I want a chatbot" |
| Who uses it? | "New cafe staff, on a phone" | "Everyone" |
| How do we know it works? | "10 of 12 test questions answered correctly" | "It is accurate" |
| What are the limits? | "One laptop, no paid API, two weeks" | "None" |
| What will we not build? | "No login, no admin page" | No answer |

If the user does not know the success measure, propose one number and ask for a yes.

## 2. Plan file

Save it as `plan.md` next to the task list.

```markdown
# Plan: <project>

Status: draft | agreed <date>

## Goal
<one or two sentences>

## In scope
## Out of scope
## Rules that must not change
## Done when
<checks that can pass or fail>

## Phases
| Phase | Result the user can see | Needs approval |
|---|---|---|

## Decisions
| Topic | Decision | Reason |
|---|---|---|

## Risks
| Risk | Impact | Action | Who decides |
|---|---|---|---|
```

## 3. Rules

- Every phase ends in something that runs or can be shown.
- If a choice depends on something unknown, such as a library or a model, plan a short trial (`RND` task) before the design.
- "Out of scope" is never empty.
- Show the plan and wait for a yes. Then create the tasks with `task-ids.md`.
- When the scope changes later, update the plan first, then the tasks.
