# Tasks: tool-library

Project code: TLB
Next number: 012

| ID | Task | Phase | Done when | Depends on | Conflicts | Status |
|---|---|---|---|---|---|---|
| TLB-SET-001 | Project setup and test command | First slice | The test command runs and passes | - | - | Done 2026-12-07 |
| TLB-DAT-002 | Tables for tools, members and loans | First slice | The database is created from an empty folder | TLB-SET-001 | - | Done 2026-12-08 |
| TLB-FEA-003 | Tool list page | First slice | Shows every tool and whether it is free | TLB-DAT-002 | - | Done 2026-12-09 |
| TLB-FEA-004 | Borrow a tool | Lending | Two requests at the same moment give one loan | TLB-FEA-003 | TLB-FEA-005 | In progress |
| TLB-FEA-005 | Return a tool | Lending | The tool shows as free again | TLB-FEA-003 | TLB-FEA-004 | To do |
| TLB-FEA-006 | Late list | Lending | Shows only loans past their return date | TLB-DAT-002 | - | To do |
| TLB-RND-007 | Try an email service for reminders | Lending | A test email arrives | TLB-SET-001 | - | Cancelled |
| TLB-FEA-008 | Volunteer login | Release | Without a login, no member name is shown | TLB-FEA-003 | - | To do |
| TLB-TST-009 | Time the lending steps with a volunteer | Release | Lend and return take under one minute | TLB-FEA-004, TLB-FEA-005 | - | To do |
| TLB-DOC-010 | README for volunteers | Release | A new volunteer starts the app without help | TLB-FEA-008 | - | To do |
| TLB-BUG-011 | Long tool names break the list on a phone | Lending | A 60-letter name fits at 360 px | TLB-FEA-003 | - | To do |
