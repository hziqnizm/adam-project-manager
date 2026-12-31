# Plan: handbook helper

Status: agreed

## Goal
Staff ask a question and get an answer from the 40-page staff handbook, with the page number.

## Done when
- 16 of 20 test questions are answered correctly.
- If the handbook has no answer, the app says so.
- An answer takes less than 10 seconds on a laptop.

## In scope
- Load the handbook, split it into parts and store them
- Search the parts and answer with a language model
- A simple web page with one question box

## Out of scope
- Login, chat history, more than one document

## Decisions
- Python and SQLite. The model runs locally.
- Search and answering stay in `app/answer.py` for now.
