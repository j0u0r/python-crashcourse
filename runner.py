"""Runs the learner's code. app.py starts this file as a separate process.

It reads one JSON request per line and writes one JSON reply per line. Keeping
it separate means an endless loop or a crash never takes the web app down: the
server just stops this process and starts a fresh one.
"""
import ast
import base64
import io
import json
import linecache
import math
import os
import re
import sys
import traceback

OUTPUT_LIMIT = 100_000
MISSING = object()


class OutputLimit(Exception):
    pass


class Capture(io.StringIO):
    """A stand-in for the screen that remembers everything printed."""

    size = 0

    def write(self, text):
        self.size += len(text)
        if self.size > OUTPUT_LIMIT:
            raise OutputLimit("Your code printed too much. Is there a loop that never ends?")
        return super().write(text)


# --------------------------------------------------------------------------
# Plots
# --------------------------------------------------------------------------
figures = []  # every figure from the current run, so checks can look at them
images = []


def collect_figures(*_args, **_kwargs):
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is None:
        return
    for number in plt.get_fignums():
        figure = plt.figure(number)
        buffer = io.BytesIO()
        figure.savefig(buffer, format="png", dpi=110, bbox_inches="tight")
        images.append(base64.b64encode(buffer.getvalue()).decode())
        figures.append(figure)
    plt.close("all")


def patch_pyplot():
    """Make plt.show() send the plot to the browser."""
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is not None and plt.show is not collect_figures:
        plt.show = collect_figures


# --------------------------------------------------------------------------
# Executing code
# --------------------------------------------------------------------------
def fresh_namespace(setup):
    namespace = {"__name__": "__main__", "__builtins__": __builtins__}
    if setup:
        exec(compile(setup, "<setup>", "exec"), namespace)
    return namespace


def no_input(prompt=""):
    raise RuntimeError("input() is not available here. Store a value in a variable instead.")


def describe_error(error, filename):
    """A traceback that shows only the learner's own code."""
    if isinstance(error, SyntaxError) and error.filename == filename:
        text = "".join(traceback.format_exception_only(type(error), error)).rstrip()
        if "____" in (error.text or ""):
            text += "\n\nReplace each ____ with your own code."
        return text
    frames = [f for f in traceback.extract_tb(error.__traceback__) if f.filename == filename]
    lines = ["Traceback (most recent call last):\n"] if frames else []
    lines += traceback.format_list(frames[-8:])
    lines += traceback.format_exception_only(type(error), error)
    text = "".join(lines).rstrip()
    if isinstance(error, NameError) and re.search(r"'_{3,}'", str(error)):
        text += "\n\nReplace each ____ with your own code."
    if isinstance(error, ModuleNotFoundError) and error.name in ("numpy", "pandas", "matplotlib"):
        text += "\n\nTo install it, stop the app and run:  python -m pip install -r requirements.txt"
    return text


def execute(code, namespace, filename="script.py", echo=False):
    """Run code and return (printed text, error text or None)."""
    linecache.cache[filename] = (len(code), None, [l + "\n" for l in code.split("\n")], filename)
    screen, error = Capture(), None
    old = sys.stdout, sys.stderr, sys.stdin
    sys.stdout = sys.stderr = screen
    sys.stdin = io.StringIO()
    try:
        tree = ast.parse(code, filename)
        last = None
        if echo and tree.body and isinstance(tree.body[-1], ast.Expr):
            last = ast.Expression(tree.body.pop().value)
        if "matplotlib" in code:
            try:
                import matplotlib.pyplot  # noqa: F401
            except ImportError:
                pass
        patch_pyplot()
        exec(compile(tree, filename, "exec"), namespace)
        if last is not None:
            value = eval(compile(last, filename, "eval"), namespace)
            if value is not None:
                print(repr(value))
        collect_figures()
    except SystemExit:
        pass
    except BaseException as problem:  # the learner can raise anything
        error = describe_error(problem, filename)
    finally:
        sys.stdout, sys.stderr, sys.stdin = old
    return screen.getvalue(), error


# --------------------------------------------------------------------------
# Checking answers
# --------------------------------------------------------------------------
def same(a, b):
    """Equality that copes with floats, arrays, DataFrames and bool-vs-int."""
    kind = type(a).__module__.split(".")[0], type(b).__module__.split(".")[0]
    if "pandas" in kind:
        return type(a) is type(b) and a.equals(b)
    if "numpy" in kind:
        import numpy as np
        a_arr, b_arr = np.asarray(a), np.asarray(b)
        if a_arr.shape != b_arr.shape or (a_arr.dtype == bool) != (b_arr.dtype == bool):
            return False
        if a_arr.dtype.kind in "fc" or b_arr.dtype.kind in "fc":
            return bool(np.allclose(a_arr, b_arr))
        return bool((a_arr == b_arr).all())
    if isinstance(a, bool) != isinstance(b, bool):
        return False
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)
    if type(a) is type(b) and isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if type(a) is type(b) and isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return a == b


def short(value):
    text = repr(value)
    return text if len(text) <= 120 else text[:117] + "..."


def make_helpers(code, namespace, output):
    """The small vocabulary used by the @@check blocks in content/*.md."""
    tree = ast.parse(code)

    def squash(text):
        return re.sub(r"\s+", " ", str(text)).strip()

    def var(name, value=MISSING, message=None):
        assert name in namespace, f"There is no `{name}` yet. Create it with exactly that name."
        found = namespace[name]
        if value is not MISSING:
            assert same(found, value), message or (
                f"`{name}` should be `{short(value)}`, but yours is `{short(found)}`.")
        return found

    def printed(text, message=None):
        assert squash(text) in squash(output), message or f"Your output should include `{squash(text)}`."

    def uses(what, message):
        """what is an ast node name such as 'For', or a regular expression."""
        node = getattr(ast, what, None) if what.isidentifier() else None
        if node is not None:
            found = any(isinstance(n, node) for n in ast.walk(tree))
        else:
            bare = "\n".join(line.split("#")[0] for line in code.split("\n"))
            found = re.search(what, bare) is not None
        assert found, message

    def returns(name, args, value, message=None):
        function = var(name)
        assert callable(function), f"`{name}` should be a function."
        found = function(*args)
        call = f"{name}({', '.join(map(repr, args))})"
        assert same(found, value), message or f"`{call}` should return `{short(value)}`, but it returned `{short(found)}`."

    def attr(obj, name, value=MISSING):
        label = type(obj).__name__ if not isinstance(obj, type) else obj.__name__
        assert hasattr(obj, name), f"`{label}` has no `{name}`."
        found = getattr(obj, name)
        if value is not MISSING:
            assert same(found, value), f"`{name}` should be `{short(value)}`, but it is `{short(found)}`."
        return found

    def raises(function, kind, message):
        try:
            function()
        except kind:
            return
        except Exception as other:
            raise AssertionError(f"{message} It raised {type(other).__name__} instead.") from None
        raise AssertionError(message)

    def shows(function):
        """Everything a function prints."""
        old, sys.stdout = sys.stdout, io.StringIO()
        try:
            function()
            return sys.stdout.getvalue()
        finally:
            sys.stdout = old

    def axes(message="Draw a plot first."):
        found = [ax for figure in figures for ax in figure.axes]
        assert found, message
        return found[-1]

    return dict(var=var, printed=printed, uses=uses, returns=returns, attr=attr, raises=raises,
                shows=shows, axes=axes, same=same, output=output, code=code, ns=namespace)


def grade(check, code, namespace, output):
    try:
        exec(compile(check, "<check>", "exec"), make_helpers(code, namespace, output))
    except AssertionError as problem:
        return False, str(problem) or "Not quite. Read the instructions again."
    except Exception as problem:
        return False, f"Your code ran, but testing it raised `{type(problem).__name__}: {problem}`."
    return True, ""


# --------------------------------------------------------------------------
# Request loop
# --------------------------------------------------------------------------
def main():
    # Keep the real stdout for replies, and point everyone else's at nothing.
    replies = os.fdopen(os.dup(1), "w", encoding="utf-8")
    os.dup2(os.open(os.devnull, os.O_WRONLY), 1)
    requests = os.fdopen(os.dup(0), "r", encoding="utf-8")
    os.dup2(os.open(os.devnull, os.O_RDONLY), 0)
    __builtins__.input = no_input

    session, namespace = None, {}
    for line in requests:
        request = json.loads(line)
        images.clear()
        reply = {"output": "", "error": None}
        try:
            if request["kind"] != "shell" or request["session"] != session:
                figures.clear()
                namespace = fresh_namespace(request.get("setup"))
                session = request["session"]
            if request["kind"] == "shell":
                reply["output"], reply["error"] = execute(request["code"], namespace, "shell", echo=True)
            else:
                reply["output"], reply["error"] = execute(request["code"], namespace)
            if request["kind"] == "check":
                if reply["error"]:
                    reply["passed"] = False
                    reply["message"] = "Your code stopped with an error. The last line of the output says why."
                else:
                    reply["passed"], reply["message"] = grade(
                        request["check"], request["code"], namespace, reply["output"])
        except ImportError as problem:
            session = None
            reply["missing"] = problem.name
            reply["error"] = reply["message"] = f"This exercise needs the {problem.name} package."
            reply["passed"] = False
        reply["images"] = list(images)
        replies.write(json.dumps(reply) + "\n")
        replies.flush()


if __name__ == "__main__":
    main()
