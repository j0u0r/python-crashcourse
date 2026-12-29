"""Coil: learn Python in your browser, on your own computer.

Start it with:  python app.py
"""
import argparse
import atexit
import datetime
import importlib.util
import json
import mimetypes
import os
import queue
import subprocess
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import assessment
import courses

HERE = Path(__file__).resolve().parent
STATIC = HERE / "static"
PROGRESS_FILE = HERE / "progress.json"
TIME_LIMIT = 10          # seconds a script may run
TIME_LIMIT_PACKAGES = 40  # the first pandas or matplotlib import can be slow

COURSES, BANK, EXERCISES = courses.load()
# Without NumPy, leave out the assessment questions that must run it.
HAS_NUMPY = importlib.util.find_spec("numpy") is not None
QUESTIONS = {e["id"]: e for c in BANK["chapters"] for e in c["exercises"]
             if HAS_NUMPY or "numpy" not in e.get("start", "")}


# --------------------------------------------------------------------------
# Running code
# --------------------------------------------------------------------------
class Worker:
    """Owns the runner.py process and restarts it when it hangs or crashes."""

    def __init__(self):
        self.lock = threading.Lock()
        self.process = None

    def start(self):
        env = dict(os.environ, MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")
        self.process = subprocess.Popen(
            [sys.executable, str(HERE / "runner.py")], cwd=str(HERE / "data"), env=env,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding="utf-8")
        self.replies = queue.Queue()
        threading.Thread(target=self.read, args=(self.process, self.replies), daemon=True).start()

    @staticmethod
    def read(process, replies):
        for line in process.stdout:
            replies.put(line)
        replies.put(None)

    def stop(self):
        if self.process:
            self.process.kill()
            self.process.wait()
            self.process = None

    def ask(self, request):
        with self.lock:
            if self.process is None or self.process.poll() is not None:
                self.start()
            text = request["code"] + request.get("setup", "")
            slow = any(name in text for name in ("numpy", "pandas", "matplotlib"))
            limit = TIME_LIMIT_PACKAGES if slow else TIME_LIMIT
            problem = None
            try:
                self.process.stdin.write(json.dumps(request) + "\n")
                self.process.stdin.flush()
                line = self.replies.get(timeout=limit)
                if line is not None:
                    return json.loads(line)
                problem = "Python stopped unexpectedly while running your code."
            except queue.Empty:
                problem = f"Stopped after {limit} seconds. Look for a loop that never ends."
            except OSError:
                problem = "Python stopped unexpectedly. Run your code again."
            self.stop()
            return {"output": "", "error": problem, "images": [], "passed": False, "message": problem}


# --------------------------------------------------------------------------
# Progress
# --------------------------------------------------------------------------
class Progress:
    def __init__(self, path):
        self.path = path
        self.lock = threading.RLock()
        self.data = self.empty()
        if path.exists():
            try:
                self.data.update(json.loads(path.read_text(encoding="utf-8")))
            except ValueError:
                path.replace(path.with_suffix(".damaged.json"))
                print("progress.json could not be read. It was renamed and a new one started.")

    @staticmethod
    def empty():
        return {"done": {}, "help": {}, "drafts": {}, "days": [], "attempt": None, "results": []}

    def save(self):
        temporary = self.path.with_suffix(".tmp")
        temporary.write_text(json.dumps(self.data, indent=1), encoding="utf-8")
        os.replace(temporary, self.path)

    def helped(self, exercise_id, kind):
        with self.lock:
            used = self.data["help"].setdefault(exercise_id, [])
            if kind not in used and exercise_id not in self.data["done"]:
                used.append(kind)
                self.save()

    def worth(self, exercise):
        used = self.data["help"].get(exercise["id"], [])
        lost = 0.3 * ("hint" in used) + 0.7 * ("solution" in used) + 0.5 * ("wrong" in used)
        return round(exercise["xp"] * (1 - lost))

    def complete(self, exercise):
        """Record a finished exercise and return the XP it earned."""
        with self.lock:
            self.touch()
            earned = 0
            if exercise["id"] not in self.data["done"]:
                earned = self.data["done"][exercise["id"]] = self.worth(exercise)
            self.save()
            return earned

    def touch(self):
        today = datetime.date.today().isoformat()
        if today not in self.data["days"]:
            self.data["days"].append(today)

    def streak(self):
        days, day, count = set(self.data["days"]), datetime.date.today(), 0
        if day.isoformat() not in days:
            day -= datetime.timedelta(days=1)
        while day.isoformat() in days:
            count += 1
            day -= datetime.timedelta(days=1)
        return count

    def summary(self):
        with self.lock:
            known = {k: v for k, v in self.data["done"].items() if k in EXERCISES}
            return {"done": known, "xp": sum(known.values()), "streak": self.streak(),
                    "help": self.data["help"], "drafts": self.data["drafts"], "results": self.data["results"],
                    "attempt": bool(self.data["attempt"])}


worker = Worker()
progress = Progress(PROGRESS_FILE)


# --------------------------------------------------------------------------
# API. Each function takes the request body and returns the reply.
# --------------------------------------------------------------------------
class BadRequest(Exception):
    pass


def find(body):
    exercise = EXERCISES.get(body.get("id"))
    if exercise is None:
        raise BadRequest("Unknown exercise.")
    return exercise


def api_state(_body):
    shown = []
    for course in COURSES:
        shown.append({**course, "chapters": [
            {**chapter, "exercises": [courses.public(e) for e in chapter["exercises"]]}
            for chapter in course["chapters"]]})
    about = {k: v for k, v in BANK.items() if k != "chapters"}
    return {"courses": shown, "assessment": {**about, "length": assessment.LENGTH, "bank": len(QUESTIONS)},
            "progress": progress.summary()}


def api_run(body):
    exercise, kind = find(body), body.get("kind")
    if kind not in ("run", "shell", "check"):
        raise BadRequest("Unknown kind of run.")
    if kind == "check" and ("check" not in exercise or exercise["id"] in QUESTIONS):
        raise BadRequest("This exercise has nothing to check.")
    reply = ask_worker(exercise, kind, str(body.get("code", "")), str(body.get("session", "")))
    if kind == "check" and reply["passed"]:
        reply["earned"] = progress.complete(exercise)
        reply["progress"] = progress.summary()
    return reply


def ask_worker(exercise, kind, code, session):
    return worker.ask({"kind": kind, "code": code, "session": session,
                       "setup": exercise.get("setup", ""), "check": exercise.get("check", "")})


def api_answer(body):
    exercise = find(body)
    if exercise["kind"] != "mcq" or exercise["id"] in QUESTIONS:
        raise BadRequest("This exercise is not multiple choice.")
    choice = exercise["options"][int(body["choice"])]
    reply = {"passed": choice["right"], "message": choice["why"]}
    if choice["right"]:
        reply["earned"] = progress.complete(exercise)
    else:
        progress.helped(exercise["id"], "wrong")
    reply["progress"] = progress.summary()
    return reply


def api_read(body):
    exercise = find(body)
    if exercise["kind"] != "read":
        raise BadRequest("This exercise needs an answer.")
    return {"earned": progress.complete(exercise), "progress": progress.summary()}


def api_help(body):
    exercise, kind = find(body), body.get("kind")
    if kind not in ("hint", "solution") or not exercise.get(kind) or exercise["id"] in QUESTIONS:
        raise BadRequest("There is no such help here.")
    progress.helped(exercise["id"], kind)
    return {"text": exercise[kind], "worth": progress.worth(exercise)}


def api_draft(body):
    exercise = find(body)
    with progress.lock:
        if body.get("code") is None:
            progress.data["drafts"].pop(exercise["id"], None)
        else:
            progress.data["drafts"][exercise["id"]] = str(body["code"])[:50_000]
        progress.save()
    return {}


def api_reset(_body):
    with progress.lock:
        progress.data = progress.empty()
        progress.save()
    return {"progress": progress.summary()}


def current_question():
    attempt = progress.data["attempt"]
    question = courses.public(QUESTIONS[attempt["next"]])
    question["hasHint"] = False
    return {"question": question, "number": len(attempt["answers"]) + 1, "length": assessment.LENGTH}


def api_assess_start(_body):
    """Begin a new attempt, or carry on with an unfinished one."""
    with progress.lock:
        attempt = progress.data["attempt"]
        if not attempt or attempt["next"] not in QUESTIONS or any(a["id"] not in QUESTIONS for a in attempt["answers"]):
            progress.data["attempt"] = {"answers": [], "next": assessment.pick([], QUESTIONS)}
            progress.save()
        return current_question()


def api_assess_answer(body):
    with progress.lock:
        attempt = progress.data["attempt"]
        if not attempt or body.get("id") != attempt["next"]:
            raise BadRequest("That question is no longer open. Reload the page.")
        question = QUESTIONS[attempt["next"]]
    given, right = "", False
    if body.get("skip"):
        given = "Skipped"
    elif question["kind"] == "mcq":
        choice = question["options"][int(body["choice"])]
        given, right = choice["text"], choice["right"]
    else:
        given = str(body.get("code", ""))
        right = bool(ask_worker(question, "check", given, "assessment").get("passed"))
    with progress.lock:
        if progress.data["attempt"] is not attempt or attempt["next"] != question["id"]:
            raise BadRequest("That question was already answered. Reload the page.")
        attempt["answers"].append({"id": question["id"], "right": right, "given": given})
        progress.touch()
        if len(attempt["answers"]) < assessment.LENGTH:
            attempt["next"] = assessment.pick(attempt["answers"], QUESTIONS)
            progress.save()
            return current_question()
        report = assessment.result(attempt["answers"], QUESTIONS)
        report["date"] = datetime.date.today().isoformat()
        report["review"] = [review(answer) for answer in attempt["answers"]]
        progress.data["results"].append(report)
        progress.data["attempt"] = None
        progress.save()
        return {"result": report, "progress": progress.summary()}


def review(answer):
    question = QUESTIONS[answer["id"]]
    if question["kind"] == "mcq":
        right = next(o for o in question["options"] if o["right"])
        best, why = right["text"], right["why"]
    else:
        best, why = question["solution"], ""
    return {**answer, "title": question["title"], "text": question["text"], "do": question["do"],
            "skill": question["skill"], "kind": question["kind"], "best": best, "why": why}


ROUTES = {"/api/state": api_state, "/api/run": api_run, "/api/answer": api_answer, "/api/read": api_read,
          "/api/help": api_help, "/api/draft": api_draft, "/api/reset": api_reset,
          "/api/assess/start": api_assess_start, "/api/assess/answer": api_assess_answer}


# --------------------------------------------------------------------------
# Web server
# --------------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def reply(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def reply_json(self, status, value):
        self.reply(status, json.dumps(value).encode(), "application/json")

    def is_local(self):
        """Refuse other websites. This server runs code, so only its own page may call it."""
        port = self.server.server_address[1]
        hosts = {f"localhost:{port}", f"127.0.0.1:{port}"}
        origin = self.headers.get("Origin")
        return self.headers.get("Host") in hosts and (origin is None or origin in {f"http://{h}" for h in hosts})

    def do_GET(self):
        if not self.is_local():
            return self.reply(403, b"Open this app at localhost.", "text/plain")
        name = self.path.split("?")[0].lstrip("/") or "index.html"
        path = (STATIC / name).resolve()
        if STATIC not in path.parents or not path.is_file():
            return self.reply(404, b"Not found", "text/plain")
        kind = {".js": "text/javascript", ".woff2": "font/woff2", ".svg": "image/svg+xml"}.get(path.suffix)
        kind = kind or mimetypes.guess_type(path.name)[0] or "text/plain"
        if kind.startswith("text/"):
            kind += "; charset=utf-8"
        self.reply(200, path.read_bytes(), kind)

    do_HEAD = do_GET

    def do_POST(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length > 2_000_000:
            self.close_connection = True
            return self.reply_json(413, {"error": "That is too long."})
        raw = self.rfile.read(length)
        # Browsers never let another site send this header here without asking first.
        if not self.is_local() or self.headers.get("X-Coil") != "1":
            return self.reply_json(403, {"error": "Requests must come from the app itself."})
        route = ROUTES.get(self.path)
        if route is None:
            return self.reply_json(404, {"error": "Not found"})
        try:
            self.reply_json(200, route(json.loads(raw or b"{}")))
        except (BadRequest, KeyError, IndexError, ValueError, TypeError, AttributeError) as problem:
            self.reply_json(400, {"error": str(problem)})

    def log_message(self, *_args):
        pass


class Server(ThreadingHTTPServer):
    daemon_threads = True
    # On Windows this option would let two programs share one port.
    allow_reuse_address = os.name != "nt"


def open_server(port):
    for candidate in range(port, port + 20):
        try:
            return Server(("127.0.0.1", candidate), Handler)
        except OSError:
            continue
    sys.exit(f"Ports {port} to {port + 19} are all busy. Try: python app.py --port 9000")


def clickable(url):
    """Ask the terminal to make the address a link. Most also do this by themselves."""
    modern = os.name != "nt" or os.environ.get("WT_SESSION") or os.environ.get("TERM_PROGRAM")
    if sys.stdout.isatty() and modern:
        return f"\033]8;;{url}\033\\\033[1;4;36m{url}\033[0m\033]8;;\033\\"
    return url


def main():
    parser = argparse.ArgumentParser(description="Learn Python in your browser.")
    parser.add_argument("--port", type=int, default=8000, help="port to use (default 8000)")
    parser.add_argument("--open", action="store_true", help="open the browser for you")
    options = parser.parse_args()

    server = open_server(options.port)
    url = f"http://localhost:{server.server_address[1]}"
    atexit.register(worker.stop)
    print(f"\n  Coil is running. Open this link:\n\n    {clickable(url)}\n\n  Press Ctrl+C to stop.\n", flush=True)
    if options.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Stopped. Your progress is saved in progress.json.")


if __name__ == "__main__":
    if sys.version_info < (3, 9):
        sys.exit("Coil needs Python 3.9 or newer.")
    main()
