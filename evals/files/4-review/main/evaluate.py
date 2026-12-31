"""Measure the app on the test questions."""

import json

from app.answer import find_section


def main():
    with open("data/questions.json", encoding="utf-8") as file:
        questions = json.load(file)
    rows = []
    for item in questions:
        actual = find_section(item["question"])
        rows.append({**item, "actual": actual, "correct": actual == item["expected"]})
    correct = sum(row["correct"] for row in rows)
    with open("results/latest.json", "w", encoding="utf-8", newline="\n") as file:
        json.dump({"correct": correct, "total": len(rows), "rows": rows}, file, indent=2)
        file.write("\n")
    print(f"{correct} of {len(rows)} correct")


if __name__ == "__main__":
    main()
