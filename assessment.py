"""The adaptive assessment: picks each question and turns answers into a score.

It uses a small item-response model. Every question has a difficulty from 1 to
5. After each answer we work out how likely every possible ability level is,
and the next question is the unused one closest to the current best estimate.
"""
import math
import random

LENGTH = 15
GRID = [i / 10 for i in range(-40, 41)]
LEVELS = [(40, "Novice"), (80, "Beginner"), (120, "Intermediate"), (160, "Advanced"), (201, "Upper advanced")]


def difficulty(question):
    return int(question["level"]) - 3


def chance(ability, question):
    guess = 0.2 if question["kind"] == "mcq" else 0.0
    return guess + (1 - guess) / (1 + math.exp(-1.7 * (ability - difficulty(question))))


def ability(answers, bank):
    weights = []
    for point in GRID:
        weight = math.exp(-point * point / 4)
        for answer in answers:
            p = chance(point, bank[answer["id"]])
            weight *= p if answer["right"] else 1 - p
        weights.append(weight)
    return sum(p * w for p, w in zip(GRID, weights)) / sum(weights)


def pick(answers, bank):
    """The next question id: near the learner's level, spread across skills."""
    used = {a["id"] for a in answers}
    level = ability(answers, bank) if answers else -0.5
    seen = [bank[a["id"]]["skill"] for a in answers]
    left = [q for q in bank.values() if q["id"] not in used]
    left.sort(key=lambda q: abs(difficulty(q) - level) + 0.6 * seen.count(q["skill"]) + random.random() * 0.5)
    return left[0]["id"]


def result(answers, bank):
    score = max(0, min(200, round(100 + 45 * ability(answers, bank))))
    skills = {}
    for answer in answers:
        question = bank[answer["id"]]
        entry = skills.setdefault(question["skill"], {"right": 0, "total": 0})
        entry["total"] += 1
        entry["right"] += answer["right"]
    return {"score": score, "level": next(name for top, name in LEVELS if score < top),
            "right": sum(a["right"] for a in answers), "total": len(answers), "skills": skills}
