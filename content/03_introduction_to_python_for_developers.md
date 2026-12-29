title: Introduction to Python for Developers
blurb: Scripts, strings, data structures and control flow, ending in a small working program.
level: Beginner
snake: Blue krait
colors: #2c5fa8 #f2f4f8 #142b52

@@chapter Scripts, variables and types | Write clear scripts and know what kind of data you hold.

@@read What makes a good script
Python is a general-purpose language: people use it for websites, automation, data and more. It is popular partly because it reads almost like English.

Two habits make scripts easier to live with:

- Name variables in **snake_case**, with words that say what they hold: `unread_messages`, not `um`.
- Use comments to explain **why**, not what. The code already says what.

```
# Suppliers bill per started hour
billed_hours = 3
```
@@start
# Suppliers bill per started hour
billed_hours = 3
hourly_rate = 45

print("Invoice total:")
print(billed_hours * hourly_rate)

@@code Fix a broken script
This script has three mistakes. Run it, read the last line of the error, fix that line, and run it again. Everyone who writes code does this all day.
@@do
- Fix the script so that it prints `Deploy finished` and then `Servers updated: 12`.
@@start
# Report on a deployment
print("Deploy finished)

servers = 12
print("Servers updated:" servers)
Print("Goodbye")
@@solution
# Report on a deployment
print("Deploy finished")

servers = 12
print("Servers updated:", servers)
print("Goodbye")
@@check
printed("Deploy finished")
printed("Servers updated: 12")
printed("Goodbye")
var("servers", 12)
@@hint
Look for a missing quote, a missing comma and a capital letter.

@@mcq Valid names
Which of these is a valid variable name that also follows Python's naming style?
@@options
- [x] `retry_count_2` :: Right. Lower case words with underscores, and digits are fine after the first character.
- [ ] `2nd_retry` :: A name cannot start with a digit.
- [ ] `retryCount` :: This works, but Python style is snake_case: `retry_count`.
- [ ] `retry-count` :: Python reads the hyphen as a minus sign.

@@code Update a variable
`x += 5` is short for `x = x + 5`. The same works for `-=`, `*=` and `/=`.
@@do
- Create `credits` with the value `50`.
- Add `25` to it with `+=`.
- Take away `10` with `-=`.
- Double it with `*=`, then print it.
@@start
# Create credits


# Update it three times

@@solution
# Create credits
credits = 50

# Update it three times
credits += 25
credits -= 10
credits *= 2
print(credits)
@@check
var("credits", 130)
uses(r"\+=", "Add with `+=`.")
uses(r"-=", "Subtract with `-=`.")
uses(r"\*=", "Double with `*=`.")
printed("130")
@@hint
The operator comes before the equals sign: `credits += 25`.

@@code Check the types
@@do
- Create `username` with the text `"jlee"`, `logins` with the whole number `42`, `load` with `0.75`, and `is_admin` with `False`.
- Print the type of each one, in that order.
@@start
# Create the four variables


# Print their types

@@solution
# Create the four variables
username = "jlee"
logins = 42
load = 0.75
is_admin = False

# Print their types
print(type(username))
print(type(logins))
print(type(load))
print(type(is_admin))
@@check
var("username", "jlee")
var("logins", 42)
var("load", 0.75)
var("is_admin", False, "`is_admin` should be the boolean `False`, without quotes and with a capital F.")
printed("<class 'str'> <class 'int'> <class 'float'> <class 'bool'>")
@@hint
Booleans are written `True` and `False`, with no quotes.

@@chapter Working with data | Strings, lists, dictionaries, tuples and sets.

@@read Which container?
Python has four built-in containers. Choose by what you need to do.

- **List** `[1, 2]`: ordered, can change. Use it for a sequence that grows or shrinks.
- **Dictionary** `{"a": 1}`: looks up values by key.
- **Tuple** `(1, 2)`: ordered, cannot change. Use it for values that belong together, such as coordinates.
- **Set** `{1, 2}`: no order and no duplicates. Use it to remove repeats and test membership.

An **f-string** puts values inside text. Start with `f` and wrap expressions in braces.

```
name = "Ada"
f"Hello {name}, 2 + 2 is {2 + 2}"
```
@@start
point = (1.35, 103.82)
tags = {"python", "web", "python"}

print(point[0])
print(tags)            # the repeat is gone
print(len(tags))

name = "Ada"
print(f"Hello {name}, you have {len(tags)} tags")

@@code Clean up text
Triple quotes let a string span several lines. String methods return a **new** string, so store the result.
@@do
- Create `banner`, a two-line string made with triple quotes: `Welcome` on the first line and `Please sign in` on the second.
- Create `email` from `raw`: remove the spaces around it with `.strip()` and make it lower case with `.lower()`.
- Create `safe` from `email`, replacing `"@"` with `" at "`.
@@start
raw = "  Mei.Tan@Example.COM "

banner = ____
email = ____
safe = ____

print(banner)
print(safe)
@@solution
raw = "  Mei.Tan@Example.COM "

banner = """Welcome
Please sign in"""
email = raw.strip().lower()
safe = email.replace("@", " at ")

print(banner)
print(safe)
@@check
b = var("banner")
assert b.strip() == "Welcome\nPlease sign in", "`banner` should have `Welcome` on one line and `Please sign in` on the next."
uses(r"(\"\"\"|''')", "Use triple quotes for `banner`.")
var("email", "mei.tan@example.com")
var("safe", "mei.tan at example.com")
@@hint
Methods can be chained: `raw.strip().lower()`.

@@code Manage a queue
@@do
- Append `"deploy"` to the end of `tasks`.
- Remove the first task with `.pop(0)` and store it in `current`.
- Store the last two tasks in `latest`, using a slice.
- Print `f"Working on {current}, {len(tasks)} left"`.
@@start
tasks = ["lint", "test", "build"]

@@solution
tasks = ["lint", "test", "build"]
tasks.append("deploy")
current = tasks.pop(0)
latest = tasks[-2:]
print(f"Working on {current}, {len(tasks)} left")
@@check
var("tasks", ["test", "build", "deploy"])
var("current", "lint")
var("latest", ["build", "deploy"])
printed("Working on lint, 3 left")
@@hint
`.pop(0)` removes the item and returns it. `tasks[-2:]` starts two from the end.

@@code Read settings from a dictionary
Asking for a missing key with brackets raises a `KeyError`. `.get()` returns a default instead.

```
config.get("theme", "light")
```
@@do
- Store the value for `"port"` in `port`.
- Store the value for `"timeout"` in `timeout`, with a default of `30`. The key does not exist yet.
- Set `"debug"` to `False` in `config`.
- Store the keys as a list in `names`.
@@start
config = {"host": "localhost", "port": 8000, "debug": True}

port = ____
timeout = ____

names = ____
@@solution
config = {"host": "localhost", "port": 8000, "debug": True}

port = config["port"]
timeout = config.get("timeout", 30)
config["debug"] = False
names = list(config.keys())
@@check
var("port", 8000)
var("timeout", 30)
uses(r"\.get\(", "Use `.get()` with a default for `timeout`.")
var("config", {"host": "localhost", "port": 8000, "debug": False})
var("names", ["host", "port", "debug"])
@@hint
`list(config.keys())` turns the keys into a list.

@@code Tuples and sets
Sets have useful operators: `a & b` for what they share, `a | b` for everything, and `a - b` for what only `a` has.
@@do
- Create a tuple `release` holding `3`, `13` and `1`.
- Unpack it into `major`, `minor` and `patch` in one line.
- Create `unique`, a set made from `visitors`.
- Create `both`, the people in `unique` and also in `members`.
@@start
visitors = ["ana", "ben", "ana", "cy", "ben"]
members = {"ben", "cy", "dee"}

release = ____

unique = ____
both = ____
@@solution
visitors = ["ana", "ben", "ana", "cy", "ben"]
members = {"ben", "cy", "dee"}

release = (3, 13, 1)
major, minor, patch = release

unique = set(visitors)
both = unique & members
@@check
var("release", (3, 13, 1))
var("major", 3); var("minor", 13); var("patch", 1)
uses(r"major\s*,\s*minor\s*,\s*patch\s*\)?\s*=", "Unpack in one line: `major, minor, patch = release`.")
var("unique", {"ana", "ben", "cy"})
var("both", {"ben", "cy"})
@@hint
Put three names, separated by commas, to the left of `=`.

@@mcq Pick the structure
You receive a million log lines and need to know, again and again, whether an IP address has been seen before. Order and counts do not matter. Which structure fits best?
@@options
- [x] A set :: Right. It keeps each address once, and testing membership stays fast at any size.
- [ ] A list :: It works, but `in` checks items one by one, which is slow for a million lines.
- [ ] A tuple :: A tuple cannot grow as new addresses arrive.
- [ ] A string of all addresses joined together :: Searching text is slow, and `1.1.1.1` would match inside `11.1.1.1`.

@@chapter Control flow and loops | Make decisions, repeat work, then put it all together.

@@read Decide and repeat
Conditions choose which code runs. Loops repeat it. Indentation shows what belongs to what.

```
for file in files:
    if file.endswith(".log"):
        print("Skipping", file)
        continue
    print("Uploading", file)
```

`continue` jumps to the next pass. `break` leaves the loop altogether.

`range(3)` counts 0, 1, 2. `range(1, 10, 2)` counts 1, 3, 5, 7, 9.

`in` and `not in` test whether something is in a container.
@@start
files = ["app.py", "debug.log", "index.html"]

for file in files:
    if file.endswith(".log"):
        print("Skipping", file)
        continue
    print("Uploading", file)

@@code Check a password
@@do
- Write a function `check(password)`.
- Return `"too short"` if it has fewer than 8 characters.
- Otherwise return `"too common"` if it is in the list `common`.
- Otherwise return `"ok"`.
@@start
common = ["password", "12345678", "qwertyui"]

def check(password):
    ____

print(check("cat"))
print(check("12345678"))
print(check("purple-tram-42"))
@@solution
common = ["password", "12345678", "qwertyui"]

def check(password):
    if len(password) < 8:
        return "too short"
    elif password in common:
        return "too common"
    else:
        return "ok"

print(check("cat"))
print(check("12345678"))
print(check("purple-tram-42"))
@@check
returns("check", ["1234567"], "too short")
returns("check", ["password"], "too common")
returns("check", ["12345678"], "too common")
returns("check", ["eightish"], "ok")
@@hint
`len(password)` counts characters. `password in common` tests the list.

@@code Collect with a loop
A common pattern: start with an empty list or a zero, loop, and add as you go.
@@do
- Loop over `response_times`.
- Append every time above `500` to `slow`.
- Add every time to `total`.
- After the loop, print `f"{len(slow)} slow, {total} ms in all"`.
@@start
response_times = [120, 640, 80, 910, 500, 230]
slow = []
total = 0

@@solution
response_times = [120, 640, 80, 910, 500, 230]
slow = []
total = 0
for time in response_times:
    if time > 500:
        slow.append(time)
    total += time
print(f"{len(slow)} slow, {total} ms in all")
@@check
uses("For", "Use a `for` loop.")
var("slow", [640, 910])
var("total", 2480)
printed("2 slow, 2480 ms in all")
@@hint
`total += time` belongs in the loop but outside the `if`.

@@code Loop through a dictionary
@@do
- Loop over `stock` with `.items()`.
- If the amount is `0`, print a line such as `Order more mice`.
- Add every amount to `count`.
@@start
stock = {"keyboards": 14, "mice": 0, "cables": 52, "docks": 0}
count = 0

@@solution
stock = {"keyboards": 14, "mice": 0, "cables": 52, "docks": 0}
count = 0
for item, amount in stock.items():
    if amount == 0:
        print(f"Order more {item}")
    count += amount
@@check
uses(r"\.items\(\)", "Loop with `.items()`.")
printed("Order more mice Order more docks")
assert "keyboards" not in output and "cables" not in output, "Only print items with an amount of 0."
var("count", 66)
@@hint
Compare with two equals signs: `amount == 0`.

@@code Retry with while
A download fails now and then. Try again until it works, but give up after 5 attempts.

`results` says what happens on each attempt.
@@do
- Loop while `attempt` is below `5`.
- On each pass, print `f"Attempt {attempt + 1}: {results[attempt]}"`.
- If that result is `"ok"`, leave the loop with `break`.
- Otherwise add 1 to `attempt`.
@@start
results = ["timeout", "timeout", "ok", "ok", "ok"]
attempt = 0

@@solution
results = ["timeout", "timeout", "ok", "ok", "ok"]
attempt = 0
while attempt < 5:
    print(f"Attempt {attempt + 1}: {results[attempt]}")
    if results[attempt] == "ok":
        break
    attempt += 1
@@check
uses("While", "Use a `while` loop.")
uses("Break", "Leave the loop with `break`.")
assert output.split("\n")[:3] == ["Attempt 1: timeout", "Attempt 2: timeout", "Attempt 3: ok"], "The first lines should be `Attempt 1: timeout`, `Attempt 2: timeout` and `Attempt 3: ok`."
assert output.count("Attempt") == 3, "Stop after the first `ok`."
var("attempt", 2)
@@hint
Put `attempt += 1` after the `if` block, so it only runs when the loop goes on.

@@mcq What gets printed?
What does this print?

```
for n in range(1, 6):
    if n % 2 == 0:
        continue
    if n == 5:
        break
    print(n, end=" ")
```
@@output
@@options
- [x] `1 3` :: Right. Even numbers are skipped, and the loop ends at 5 before printing it.
- [ ] `1 3 5` :: `break` runs before `print` when `n` is 5.
- [ ] `2 4` :: `continue` skips the even numbers.
- [ ] `1` :: `continue` only skips one pass. The loop goes on to 3.

@@code Build it: a packing list
Time to put everything together. A trip planner holds what each person needs per day. Scale it to the group and compare it with what is already packed.
@@do
- Write a function `packing_list(per_person, people, days, packed)`.
- For every item in the dictionary `per_person`, the amount needed is `per_person[item] * people * days`.
- Subtract what is in `packed`. Items missing from `packed` count as 0.
- Return a dictionary with only the items still missing, and how many of each.
@@start
def packing_list(per_person, people, days, packed):
    missing = {}
    ____
    return missing

needs = {"water": 3, "snacks": 2, "masks": 1}
packed = {"water": 10, "masks": 8}

print(packing_list(needs, 2, 4, packed))
# Expected: {'water': 14, 'snacks': 16}
@@solution
def packing_list(per_person, people, days, packed):
    missing = {}
    for item, amount in per_person.items():
        needed = amount * people * days
        short = needed - packed.get(item, 0)
        if short > 0:
            missing[item] = short
    return missing

needs = {"water": 3, "snacks": 2, "masks": 1}
packed = {"water": 10, "masks": 8}

print(packing_list(needs, 2, 4, packed))
# Expected: {'water': 14, 'snacks': 16}
@@check
returns("packing_list", [{"water": 3, "snacks": 2, "masks": 1}, 2, 4, {"water": 10, "masks": 8}], {"water": 14, "snacks": 16})
returns("packing_list", [{"tent": 1}, 1, 1, {}], {"tent": 1})
returns("packing_list", [{"tent": 1}, 1, 1, {"tent": 5}], {})
@@hint
Loop with `.items()`, read the packed amount with `packed.get(item, 0)`, and only add an item when the difference is above 0.
