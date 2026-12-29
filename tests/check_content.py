"""Checks every exercise: solutions must pass, starter code must not.

Run it after editing content/*.md:  python tests/check_content.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import app  # noqa: E402

problems, count = [], {}


def run(exercise, kind, code):
    return app.ask_worker(exercise, kind, code, "test")


for name, exercise in app.EXERCISES.items():
    kind = exercise["kind"]
    count[kind] = count.get(kind, 0) + 1
    if kind == "code":
        missing = [part for part in ("start", "solution", "check", "do") if not exercise.get(part)]
        if missing:
            problems.append(f"{name}: missing {missing}")
            continue
        reply = run(exercise, "check", exercise["solution"])
        if not reply["passed"]:
            problems.append(f"{name}: solution fails: {reply['message']}\n{reply['error']}")
        reply = run(exercise, "check", exercise["start"])
        if reply["passed"]:
            problems.append(f"{name}: starter code already passes")
    elif kind == "read" and exercise.get("start"):
        reply = run(exercise, "run", exercise["start"])
        if reply["error"]:
            problems.append(f"{name}: example fails: {reply['error']}")
    elif kind == "mcq":
        texts = [o["text"] for o in exercise["options"]]
        if len(set(texts)) != len(texts):
            problems.append(f"{name}: two options are the same")
        if exercise["output"]:  # the right option claims to be what the code prints
            block = re.search(r"```\n(.*?)```", exercise["text"], re.S)[1]
            reply = run(exercise, "run", block)
            printed = (reply["error"] or reply["output"]).strip().split("\n")
            printed = printed[-1].split(":")[0] if reply["error"] else " ".join(printed)
            answer = next(o["text"] for o in exercise["options"] if o["right"])
            if printed not in answer.replace("`", ""):
                problems.append(f"{name}: code prints {printed!r}, answer says {answer!r}")

print(count)
print("\n".join(problems) or "Every exercise is fine.")
sys.exit(bool(problems))
