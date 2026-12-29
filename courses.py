"""Reads the course files in content/*.md. The format is described in README.md."""
import random
import re
from pathlib import Path

CONTENT = Path(__file__).resolve().parent / "content"
XP = {"code": 100, "mcq": 50, "read": 50}
KINDS = tuple(XP)
SECTIONS = {"do", "start", "solution", "check", "hint", "setup", "options", "output", "meta"}


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parse_options(text, seed):
    options = []
    for line in text.split("\n"):
        match = re.match(r"- \[( |x)\] (.*?)(?: :: (.*))?$", line)
        if match:
            options.append({"text": match[2], "right": match[1] == "x", "why": match[3] or ""})
    if sum(o["right"] for o in options) != 1:
        raise ValueError(f"{seed}: mark exactly one option with [x]")
    random.Random(seed).shuffle(options)
    return options


def parse_file(path):
    course = {"id": re.sub(r"^\d+_", "", path.stem).replace("_", "-"), "chapters": []}
    lines = path.read_text(encoding="utf-8").split("\n")
    while lines and not lines[0].startswith("@@"):
        key, _, value = lines.pop(0).partition(":")
        if value:
            course[key.strip()] = value.strip()

    exercise, section, sections = None, None, {}

    def finish():
        if exercise is None:
            return
        parts = {name: "\n".join(body).strip("\n") for name, body in sections.items()}
        exercise["text"] = parts.pop("text", "")
        exercise["output"] = "output" in parts
        exercise.update({k: v for k, v in parts.items() if k in ("start", "solution", "check", "hint", "setup")})
        exercise["do"] = [d[2:] for d in parts.get("do", "").split("\n") if d.startswith("- ")]
        if exercise["kind"] == "mcq":
            exercise["options"] = parse_options(parts["options"], exercise["id"])
        for pair in parts.get("meta", "").split("\n"):
            key, _, value = pair.partition(":")
            if value:
                exercise[key.strip()] = value.strip()

    for line in lines:
        match = re.match(r"@@(\w+) ?(.*)$", line)
        if not match:
            if section is not None:
                sections[section].append(line)
            continue
        word, rest = match[1], match[2].strip()
        if word == "chapter":
            finish()
            exercise = section = None
            title, _, blurb = rest.partition(" | ")
            course["chapters"].append({"title": title, "blurb": blurb, "exercises": []})
        elif word in KINDS:
            finish()
            exercise = {"id": f"{course['id']}/{slugify(rest)}", "kind": word, "title": rest, "xp": XP[word]}
            course["chapters"][-1]["exercises"].append(exercise)
            section, sections = "text", {"text": []}
        elif word in SECTIONS:
            section = word
            sections[section] = []
        else:
            raise ValueError(f"{path.name}: unknown marker @@{word}")
    finish()
    return course


def load():
    """Return (list of courses, assessment question bank, every exercise by id)."""
    found = [parse_file(path) for path in sorted(CONTENT.glob("*.md"))]
    everything = {}
    for course in found:
        for chapter in course["chapters"]:
            for exercise in chapter["exercises"]:
                if exercise["id"] in everything:
                    raise ValueError(f"Two exercises share the id {exercise['id']}")
                everything[exercise["id"]] = exercise
    bank = next(c for c in found if c.get("type") == "assessment")
    return [c for c in found if c is not bank], bank, everything


def public(exercise):
    """What the browser may see: no solutions, checks or right answers."""
    shown = {k: exercise[k] for k in ("id", "kind", "title", "xp", "text", "do", "start") if k in exercise}
    shown["hasHint"] = bool(exercise.get("hint"))
    if exercise["kind"] == "mcq":
        shown["options"] = [o["text"] for o in exercise["options"]]
    return shown
