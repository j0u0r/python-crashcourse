title: Introduction to Python
blurb: Variables, lists, functions, packages and NumPy. Start here if you are new to code.
level: Beginner
snake: Coral snake
colors: #d6453d #f4c542 #20313c

@@chapter Python basics | Use Python as a calculator, name your values and learn the main types.

@@read Your first lines of Python
Python runs a script from top to bottom, one line at a time. `print()` shows a value on screen. Without it, a script works silently.

Anything after a `#` is a comment. Python skips it; it is there for people.

```
# Seats left on the bus
print(44 - 17)
```

The editor on the right is live. Press **Run code** to try the example, then change a number and run it again.
@@start
# Seats left on the bus
print(44 - 17)

# Python knows the usual order of operations
print(2 + 3 * 4)
print((2 + 3) * 4)

@@code A Python calculator
Beyond `+`, `-`, `*` and `/`, Python has `**` for powers and `%` for the remainder after division.

You are packing 50 cookies into boxes of 8.
@@do
- Print how many cookies are left over once every full box is packed. Use `%`.
- Print 2 to the power of 10. Use `**`.
@@start
# Cookies left over
print(50 ____ 8)

# 2 to the power of 10
print(____)
@@solution
# Cookies left over
print(50 % 8)

# 2 to the power of 10
print(2 ** 10)
@@check
uses(r"50\s*%\s*8", "Use `50 % 8` for the leftover cookies.")
printed("2")
uses(r"2\s*\*\*\s*10", "Use `**` to raise 2 to the power of 10.")
printed("1024")
@@hint
`17 % 5` is 2, because 5 fits into 17 three times with 2 left over.

@@code Name your values
A variable gives a value a name so you can use it again. Create one with a single `=`.

```
ticket_price = 12
```

A savings account holds 200 dollars and grows by a factor of 1.05 every year. After `n` years it holds the starting amount times `1.05 ** n`.
@@do
- Create `savings` with the value `200`.
- Create `growth` with the value `1.05`.
- Calculate the balance after 6 years using both variables. Store it in `balance` and print it.
@@start
# Create savings and growth


# Balance after 6 years
balance = ____

@@solution
# Create savings and growth
savings = 200
growth = 1.05

# Balance after 6 years
balance = savings * growth ** 6
print(balance)
@@check
var("savings", 200)
var("growth", 1.05)
var("balance", 200 * 1.05 ** 6)
uses(r"balance\s*=.*savings", "Use the `savings` variable to calculate `balance`, not the number.")
uses(r"balance\s*=.*growth", "Use the `growth` variable to calculate `balance`, not the number.")
printed("268.01")
@@hint
Multiply `savings` by `growth ** 6`, then pass `balance` to `print()`.

@@mcq Which type is it?
Every value has a type. The four you meet first are `int` (whole numbers), `float` (numbers with a decimal point), `str` (text) and `bool` (`True` or `False`).

What does this print?

```
print(type(8 / 2))
```
@@output
@@options
- [x] `<class 'float'>` :: Right. `/` always gives a float, even when the answer is whole. `8 / 2` is `4.0`.
- [ ] `<class 'int'>` :: The answer is whole, but `/` always produces a float. Use `//` if you want an int.
- [ ] `<class 'str'>` :: No quotes are involved, so this is a number.
- [ ] `4` :: `type()` gives the type of the value, not the value.

@@code Convert between types
Python will not glue text and numbers together for you. `"Total: " + 5` is an error. Convert with `str()`, `int()` or `float()` first.

```
"Total: " + str(5)   # 'Total: 5'
int("12") + 1        # 13
```
@@do
- `steps_text` holds a number as text. Convert it to an integer called `steps`.
- Add 1500 to `steps` and store the result in `total`.
- Print `Total steps: 9700` by joining text with `total`. Use `str()`.
@@start
steps_text = "8200"

# Convert to an integer
steps = ____

# Add 1500
total = ____

# Print the message
print("Total steps: " + ____)
@@solution
steps_text = "8200"

# Convert to an integer
steps = int(steps_text)

# Add 1500
total = steps + 1500

# Print the message
print("Total steps: " + str(total))
@@check
var("steps", 8200)
var("total", 9700)
printed("Total steps: 9700")
uses(r"str\(", "Convert `total` with `str()` before joining it to the text.")
@@hint
`int(steps_text)` turns `"8200"` into `8200`. Going the other way, `str(total)` gives you text.

@@chapter Lists | Keep many values in one place, then pick out and change the ones you need.

@@read Many values, one name
A list holds values in order. Write it with square brackets.

```
temps = [31, 29, 33, 30]
```

Each value has an index, counted **from zero**. Negative indexes count back from the end.

```
temps[0]     # 31, the first
temps[-1]    # 30, the last
temps[1:3]   # [29, 33], from index 1 up to but not including 3
```

A list can mix types, and can even contain other lists.
@@start
temps = [31, 29, 33, 30]

print(temps[0])
print(temps[-1])
print(temps[1:3])

# Leave out one end of a slice to go all the way
print(temps[:2])
print(temps[2:])

@@code Build a list
You are planning a hike with four sections. The lengths in km are already in variables.
@@do
- Create a list `route` holding, in order: `"forest"`, `forest`, `"ridge"`, `ridge`, `"lake"`, `lake`.
- Print `route`.
- Print the type of `route`.
@@start
forest = 4.2
ridge = 6.8
lake = 3.1

# Create route
route = [____]

# Print route and its type

@@solution
forest = 4.2
ridge = 6.8
lake = 3.1

# Create route
route = ["forest", forest, "ridge", ridge, "lake", lake]

# Print route and its type
print(route)
print(type(route))
@@check
var("route", ["forest", 4.2, "ridge", 6.8, "lake", 3.1])
printed("['forest', 4.2, 'ridge', 6.8, 'lake', 3.1]")
printed("<class 'list'>")
@@hint
Text goes in quotes; variable names do not. Separate every item with a comma.

@@code Pick out values
`route` alternates between a name and a length. Use indexes and slices to take it apart.
@@do
- Store the length of the ridge section in `ridge_km`.
- Store the last item in `last_km` using a negative index.
- Store the first two items as a list called `first_section`, using a slice.
- Print the total of `ridge_km` and `last_km`.
@@start
route = ["forest", 4.2, "ridge", 6.8, "lake", 3.1]

ridge_km = route[____]
last_km = route[____]
first_section = route[____]

@@solution
route = ["forest", 4.2, "ridge", 6.8, "lake", 3.1]

ridge_km = route[3]
last_km = route[-1]
first_section = route[:2]
print(ridge_km + last_km)
@@check
var("ridge_km", 6.8)
var("last_km", 3.1)
uses(r"\[\s*-\s*1\s*\]", "Use a negative index to get the last item.")
var("first_section", ["forest", 4.2])
printed("9.9", "Print `ridge_km + last_km`.")
@@hint
Count from zero: `"forest"` is 0, `4.2` is 1, `"ridge"` is 2. The slice `[:2]` stops before index 2.

@@code Lists inside lists
Storing each section as its own small list keeps names and lengths together. Use two pairs of brackets to reach inside: the first picks the inner list, the second picks an item from it.

```
grid = [["a", 1], ["b", 2]]
grid[1][0]   # 'b'
```
@@do
- Print the whole `"lake"` list from `sections`.
- Store the length of the ridge section in `ridge_km` using two pairs of brackets.
@@start
sections = [["forest", 4.2],
            ["ridge", 6.8],
            ["lake", 3.1]]

# Print the lake list


# Length of the ridge section
ridge_km = ____
@@solution
sections = [["forest", 4.2],
            ["ridge", 6.8],
            ["lake", 3.1]]

# Print the lake list
print(sections[2])

# Length of the ridge section
ridge_km = sections[1][1]
@@check
printed("['lake', 3.1]")
var("ridge_km", 6.8)
uses(r"sections\[.+?\]\s*\[.+?\]", "Reach the length with two pairs of brackets on `sections`.")
@@hint
`sections[1]` is `["ridge", 6.8]`. Add another `[1]` to get the number.

@@code Change, add and delete
Assign to an index to replace an item. Join lists with `+`. Remove an item with `del`.

```
del basket[0]
```
@@do
- The second price was wrong. Change it to `3.5`.
- Add `["honey", 7.2]` to the end with `+` and store the result in `longer`.
- Delete `"salt"` and its price from `longer`.
- Print `longer`.
@@start
basket = ["bread", 3.0, "eggs", 4.0, "salt", 1.1]

# Correct the price of eggs... check which index that is!
basket[____] = ____

# Add honey
longer = basket + ____

# Delete salt and its price
del longer[____]

print(longer)
@@solution
basket = ["bread", 3.0, "eggs", 4.0, "salt", 1.1]

# Correct the price of eggs... check which index that is!
basket[3] = 3.5

# Add honey
longer = basket + ["honey", 7.2]

# Delete salt and its price
del longer[4:6]

print(longer)
@@check
var("basket", ["bread", 3.0, "eggs", 3.5, "salt", 1.1])
var("longer", ["bread", 3.0, "eggs", 3.5, "honey", 7.2])
uses("Delete", "Use `del` to remove salt and its price.")
printed("['bread', 3.0, 'eggs', 3.5, 'honey', 7.2]")
@@hint
The second price sits at index 3. `del` accepts a slice, so `del longer[4:6]` removes two items at once.

@@mcq Copy or same list?
What does this print?

```
a = [1, 2, 3]
b = a
b[0] = 99
print(a[0])
```
@@output
@@options
- [x] `99` :: Right. `b = a` makes a second name for the same list. Use `a[:]` or `list(a)` for a real copy.
- [ ] `1` :: That would be true for a copy, but `b = a` only adds a second name for the same list.
- [ ] `TypeError` :: Lists can be changed in place, so this runs without an error.
- [ ] `[99, 2, 3]` :: The code prints only the first item.

@@chapter Functions and packages | Use code other people wrote: functions, methods and packages.

@@read Functions, methods and packages
A **function** is a named piece of code that solves one task. You have used `print()` and `type()`.

```
longest = max([4.2, 6.8, 3.1])
```

A **method** is a function that belongs to a value. Call it with a dot.

```
"kyoto".upper()        # 'KYOTO'
[3, 1, 3].count(3)     # 2
```

A **package** is a collection of code you import before use.

```
import math
math.sqrt(81)          # 9.0
```

To read about a function, call `help()`.
@@start
lengths = [4.2, 6.8, 3.1]

print(max(lengths))
print(len(lengths))
print("kyoto".upper())

import math
print(math.sqrt(81))

help(round)

@@code Built-in functions
`round(number, digits)` takes a second, optional argument. `sorted(items, reverse=True)` returns a new list in descending order.
@@do
- Store the number of items in `scores` as `how_many`.
- Store the average, rounded to 1 decimal place, as `average`. Use `sum()`.
- Store the scores from high to low as `ranking`.
@@start
scores = [72, 88, 95, 61, 79, 84]

how_many = ____
average = ____
ranking = ____

print(how_many, average, ranking)
@@solution
scores = [72, 88, 95, 61, 79, 84]

how_many = len(scores)
average = round(sum(scores) / how_many, 1)
ranking = sorted(scores, reverse=True)

print(how_many, average, ranking)
@@check
var("how_many", 6)
var("average", 79.8)
var("ranking", [95, 88, 84, 79, 72, 61])
var("scores", [72, 88, 95, 61, 79, 84], "Leave `scores` in its original order. `sorted()` gives you a new list.")
@@hint
The average is `sum(scores) / len(scores)`. Wrap that in `round(..., 1)`.

@@code String and list methods
Different types have different methods. Strings have `.upper()`, `.replace()` and `.count()`. Lists have `.append()`, `.index()` and `.reverse()`.

List methods such as `.append()` change the list itself and return nothing.
@@do
- Store `city` in capital letters as `shout`.
- Print how many times the letter `"a"` appears in `city`.
- Add `"Hanoi"` to the end of `stops` with a method.
- Print the index of `"Bangkok"` in `stops`.
@@start
city = "kuala lumpur"
stops = ["Singapore", "Kuala Lumpur", "Bangkok"]

shout = ____

@@solution
city = "kuala lumpur"
stops = ["Singapore", "Kuala Lumpur", "Bangkok"]

shout = city.upper()
print(city.count("a"))
stops.append("Hanoi")
print(stops.index("Bangkok"))
@@check
var("shout", "KUALA LUMPUR")
uses(r"\.count\(", "Count the letters with `.count()`.")
var("stops", ["Singapore", "Kuala Lumpur", "Bangkok", "Hanoi"])
uses(r"\.index\(", "Find the position with `.index()`.")
printed("2 2")
@@hint
Call each method on the value it belongs to: `city.count("a")`, `stops.append("Hanoi")`.

@@code Import what you need
Import a whole package and use its name as a prefix, or import one thing with `from`.

```
import math
from math import radians
```

A sprinkler waters a circle with a radius of 4.5 metres.
@@do
- Import the `math` package.
- Calculate the area, pi times the radius squared, and store it in `area`. Use `math.pi`.
- Import only `ceil` from `math`, then store `area` rounded up in `tiles`.
@@start
# Import math


radius = 4.5
area = ____

# Import ceil


tiles = ____
print(area, tiles)
@@solution
# Import math
import math

radius = 4.5
area = math.pi * radius ** 2

# Import ceil
from math import ceil

tiles = ceil(area)
print(area, tiles)
@@check
import math as m
uses("Import", "Import the package with `import math`.")
var("area", m.pi * 4.5 ** 2)
uses(r"from\s+math\s+import\s+ceil", "Use `from math import ceil`.")
var("tiles", 64)
@@hint
Because you imported `ceil` by name, call it as `ceil(area)` without the prefix.

@@code Write your own function
Define a function with `def`. Values go in through parameters and come out through `return`.

```
def double(x):
    return x * 2
```
@@do
- Define `fahrenheit(celsius)` that returns `celsius * 9 / 5 + 32`.
- Call it with `30` and store the result in `today`.
@@start
# Define the function


# Convert 30 degrees
today = ____
print(today)
@@solution
# Define the function
def fahrenheit(celsius):
    return celsius * 9 / 5 + 32

# Convert 30 degrees
today = fahrenheit(30)
print(today)
@@check
returns("fahrenheit", [0], 32)
returns("fahrenheit", [100], 212)
var("today", 86)
@@hint
The body of the function must be indented by four spaces and start with `return`.

@@chapter NumPy | Calculate with whole collections of numbers at once.

@@read Why NumPy
Try to divide a list by a number and Python raises a `TypeError`. NumPy's **array** does the calculation on every element.

```
import numpy as np

km = np.array([4.2, 6.8, 3.1])
km * 0.621     # every value converted to miles
```

An array holds a single type. Mix numbers and text and everything becomes text.

Comparisons work on every element too, giving an array of `True` and `False` that you can use to select values.

```
km[km > 4]     # array([4.2, 6.8])
```
@@start
import numpy as np

km = np.array([4.2, 6.8, 3.1])

print(km * 0.621)
print(km > 4)
print(km[km > 4])

@@code Your first array
Six runners recorded their distance in km and their time in hours.
@@do
- Import `numpy` as `np`.
- Turn both lists into arrays called `np_km` and `np_hours`.
- Calculate every runner's speed (distance divided by time) and store it in `speed`.
- Print `speed`.
@@start
km = [10, 5, 21.1, 8, 10, 42.2]
hours = [0.9, 0.5, 1.8, 0.8, 1.1, 3.9]

# Import numpy


np_km = ____
np_hours = ____
speed = ____

@@solution
km = [10, 5, 21.1, 8, 10, 42.2]
hours = [0.9, 0.5, 1.8, 0.8, 1.1, 3.9]

# Import numpy
import numpy as np

np_km = np.array(km)
np_hours = np.array(hours)
speed = np_km / np_hours
print(speed)
@@check
import numpy as np
uses(r"import\s+numpy\s+as\s+np", "Import the package with `import numpy as np`.")
a, b = np.array([10, 5, 21.1, 8, 10, 42.2]), np.array([0.9, 0.5, 1.8, 0.8, 1.1, 3.9])
var("np_km", a, "`np_km` should be an array made from `km`.")
var("np_hours", b, "`np_hours` should be an array made from `hours`.")
var("speed", a / b)
printed("11.11")
@@hint
`np.array(km)` makes the array. Two arrays of the same length can be divided directly.

@@code Select with a condition
Find the fast runners by comparing the whole array to a number.
@@do
- Create `fast`, a boolean array that is `True` where `speed` is above `11`.
- Print `fast`.
- Use `fast` to select those speeds and store them in `fast_speeds`.
@@start
import numpy as np
speed = np.array([11.1, 10.0, 11.7, 10.0, 9.1, 10.8])

fast = ____

fast_speeds = ____
@@solution
import numpy as np
speed = np.array([11.1, 10.0, 11.7, 10.0, 9.1, 10.8])

fast = speed > 11
print(fast)
fast_speeds = speed[fast]
@@check
import numpy as np
var("fast", np.array([True, False, True, False, False, False]))
printed("[ True False True False False False]")
var("fast_speeds", np.array([11.1, 11.7]))
@@hint
Put the boolean array inside square brackets: `speed[fast]`.

@@code Two dimensions
A 2D array has rows and columns. Select with `array[row, column]`. A colon on its own means "all of them".

```
grid[0, :]    # the first row
grid[:, 1]    # the second column
```

Each row here is one runner: distance, then hours.
@@do
- Print the shape of `runs`.
- Store the third runner's row in `third`.
- Store the whole distance column in `distances`.
- Store the hours of the last runner in `last_hours`.
@@start
import numpy as np
runs = np.array([[10, 0.9],
                 [5, 0.5],
                 [21.1, 1.8],
                 [8, 0.8]])

# Print the shape

third = ____
distances = ____
last_hours = ____
@@solution
import numpy as np
runs = np.array([[10, 0.9],
                 [5, 0.5],
                 [21.1, 1.8],
                 [8, 0.8]])

# Print the shape
print(runs.shape)
third = runs[2, :]
distances = runs[:, 0]
last_hours = runs[-1, 1]
@@check
import numpy as np
printed("(4, 2)")
var("third", np.array([21.1, 1.8]))
var("distances", np.array([10, 5, 21.1, 8]))
var("last_hours", 0.8)
@@hint
`.shape` is an attribute, so it has no parentheses. The distance column is column 0.

@@code Average, median and outliers
The mean and the median tell different stories when one value is extreme.

One of these commute times was typed in wrongly.
@@do
- Store the mean of `minutes` in `mean` and the median in `middle`. Use `np.mean()` and `np.median()`.
- Create `clean`, holding only the values below `200`.
- Print the mean of `clean`.
@@start
import numpy as np
minutes = np.array([35, 42, 38, 4000, 40, 31])

mean = ____
middle = ____
print(mean, middle)

clean = ____

@@solution
import numpy as np
minutes = np.array([35, 42, 38, 4000, 40, 31])

mean = np.mean(minutes)
middle = np.median(minutes)
print(mean, middle)

clean = minutes[minutes < 200]
print(np.mean(clean))
@@check
import numpy as np
m = np.array([35, 42, 38, 4000, 40, 31])
var("mean", np.mean(m))
var("middle", 39.0)
var("clean", np.array([35, 42, 38, 40, 31]))
printed("37.2")
@@hint
Filter the array with its own condition: `minutes[minutes < 200]`.

@@mcq Lists and arrays add differently
What does this print?

```
import numpy as np
a = [1, 2]
b = np.array([1, 2])
print(a + a, b + b)
```
@@output
@@options
- [x] `[1, 2, 1, 2] [2 4]` :: Right. `+` joins lists, but adds arrays element by element.
- [ ] `[2, 4] [2 4]` :: Lists do not do arithmetic. `+` joins them.
- [ ] `[1, 2, 1, 2] [1 2 1 2]` :: Arrays add element by element. Use `np.concatenate()` to join them.
- [ ] `[2, 4] [1 2 1 2]` :: It is the other way round.
