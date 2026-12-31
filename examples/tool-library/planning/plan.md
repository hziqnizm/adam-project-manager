# Plan: tool-library

Status: agreed 2026-12-07

## Goal

Members of a community centre can see which tools are free and borrow one from their phone. Today this is a paper list, and tools go missing.

## In scope

- A page that lists the tools and shows which are free
- Borrow and return, with the member's name and the return date
- A list of late tools for the volunteer at the desk

## Out of scope

- Payments and deposits
- Booking a tool for a future date
- A mobile app

## Rules that must not change

- One tool can only be borrowed by one member at a time.
- Members see that a tool is taken, but not who has it.

## Done when

- A volunteer can lend and take back a tool in under one minute.
- Two members who press "Borrow" at the same moment cannot both get the tool.
- A new volunteer can start the app by following the README.

## Phases

| Phase | Result the user can see | Needs approval |
|---|---|---|
| First slice | The tool list on a page, read from the database | No |
| Lending | Borrow, return and the late list | No |
| Release | The app running on the centre's computer | Yes, before real member names are added |

## Decisions

| Topic | Decision | Reason |
|---|---|---|
| Database | SQLite | One computer, about 200 tools, nothing to install |
| Reminders | A late list, no email | Email needs an outside service and member addresses |

## Risks

| Risk | Impact | Action | Who decides |
|---|---|---|---|
| Member names are personal data | Names could leak | Only volunteers can see them, behind a login | The centre |
| The computer breaks | The loan list is lost | Daily copy of the database to a USB drive | The centre |
