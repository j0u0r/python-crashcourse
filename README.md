# Coil

Learn Python in your browser with hands-on coding challenges. Everything runs on your own computer.

## Start

You need Python 3.9 or newer. In a terminal, go to this folder and run:

```
python -m pip install -r requirements.txt
python app.py
```

Then click the link it prints, normally http://localhost:8000. On macOS and Linux the command may be `python3`. Press Ctrl+C to stop.

The first command installs NumPy, pandas and Matplotlib. Only the exercises about those packages need them. If pip refuses because the environment is "externally managed", make a virtual environment first:

```
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
```

Options: `python app.py --port 9000` uses another port, and `--open` opens the browser for you. If a port is busy, the next free one is used.

## Keys

- Ctrl+Enter (Cmd+Enter): run code
- Ctrl+Shift+Enter (Cmd+Shift+Enter): submit answer
- Ctrl+/ (Cmd+/): comment or uncomment
- Esc: leave the editor with the keyboard

## XP

Coding exercises are worth 100 XP; lessons and questions 50. A hint costs 30% and the solution 70%. A wrong pick on a question halves its XP.

## Files

- `app.py`: web server, saved progress
- `runner.py`: runs and checks your code in a separate process
- `courses.py`, `assessment.py`: read the courses, pick and score assessment questions
- `content/*.md`: every lesson, exercise and question
- `static/`: the web page
- `progress.json`: your XP, code and results. Copy it to keep a backup.

## Add your own exercises

Open a file in `content/` and add a block under a `@@chapter`:

```
@@code Double it
Some explanation. `Code`, **bold**, lists and fenced code blocks work.
@@do
- Create `answer` with the value `42`.
@@start
answer = ____
@@solution
answer = 42
@@check
var("answer", 42)
@@hint
Use a single equals sign.
```

`@@check` is ordinary Python. Use `assert condition, "message"` or the helpers in `make_helpers` in `runner.py`: `var`, `printed`, `uses`, `returns`, `attr`, `raises`, `shows`, `axes`. Use `@@setup` for code that should run first, unseen.

Then restart the app, and test every exercise with `python tests/check_content.py`.

## Safety

The app runs whatever Python you type, with your own permissions, just like a script in a terminal. It only listens on this computer and refuses requests from other websites. Do not put it on the internet.

## Credits

The topic order follows DataCamp's public course outlines. All lessons, exercises and questions are original, and Coil is not connected to DataCamp. Editor: CodeMirror 5 (MIT). Fonts: Schibsted Grotesk and JetBrains Mono (OFL). Licences are in `static/vendor/`.
