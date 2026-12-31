"""Find the handbook section that answers a question."""

import json
import re

from app.config import MIN_MATCHES, NO_ANSWER


SKIP = set("a an the is are am i do does my to at on in of for when what where which who how can".split())


def words(text):
    """Return the first letters of each useful word, so 'paid' and 'pays' are closer."""
    return [word[:4] for word in re.findall(r"\w+", text.lower()) if word not in SKIP]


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
