"""Find the handbook section that answers a question."""

import json

from app.config import MIN_MATCHES, NO_ANSWER


def words(text):
    return text.split()


def load_handbook():
    with open("data/handbook.json", encoding="utf-8") as file:
        return json.load(file)


def find_section(question):
    asked = set(words(question))
    best, best_score = NO_ANSWER, MIN_MATCHES - 1
    for name, text in load_handbook().items():
        score = len(asked & set(words(text)))
        if score > best_score:
            best, best_score = name, score
    return best
