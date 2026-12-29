title: Intermediate Python
blurb: Plot data, work with dictionaries and pandas, control the flow and simulate chance.
level: Beginner
snake: Emerald tree boa
colors: #1f8a5b #e9f0dc #0f4f3a

@@chapter Matplotlib | Draw line plots, scatter plots and histograms, then make them readable.

@@read Plots in three lines
Matplotlib's `pyplot` builds up a plot one command at a time. Nothing appears until you call `plt.show()`.

```
import matplotlib.pyplot as plt

plt.plot(x, y)       # a line: good for change over time
plt.scatter(x, y)    # dots: good for comparing two measures
plt.hist(values)     # bars: good for seeing a distribution
plt.show()
```

Run the example. The plot opens in the **Plots** tab.
@@start
import matplotlib.pyplot as plt

hour = [6, 8, 10, 12, 14, 16, 18, 20]
visitors = [12, 45, 60, 98, 85, 70, 110, 64]

plt.plot(hour, visitors)
plt.show()

@@code Draw a line plot
The first argument goes on the horizontal axis and the second on the vertical axis.
@@do
- Import `matplotlib.pyplot` as `plt`.
- Draw a line plot with `year` on the horizontal axis and `riders` on the vertical axis.
- Show the plot.
@@start
year = [2018, 2019, 2020, 2021, 2022, 2023, 2024]
riders = [3.1, 3.4, 1.8, 2.1, 2.9, 3.5, 3.9]

# Import pyplot


# Draw and show the line plot

@@solution
year = [2018, 2019, 2020, 2021, 2022, 2023, 2024]
riders = [3.1, 3.4, 1.8, 2.1, 2.9, 3.5, 3.9]

# Import pyplot
import matplotlib.pyplot as plt

# Draw and show the line plot
plt.plot(year, riders)
plt.show()
@@check
ax = axes()
assert ax.lines, "Use `plt.plot()` to draw a line."
assert list(ax.lines[0].get_xdata()) == ns["year"], "Put `year` first so it goes on the horizontal axis."
assert list(ax.lines[0].get_ydata()) == ns["riders"], "Put `riders` second so it goes on the vertical axis."
uses(r"plt\.show\(", "Finish with `plt.show()`.")
@@hint
`plt.plot(x_values, y_values)` and then `plt.show()`.

@@code Scatter plot on a log scale
When a few values are far larger than the rest, a logarithmic axis spreads the small ones out. Each step on the axis multiplies instead of adding.
@@do
- Draw a scatter plot with `population` on the horizontal axis and `stations` on the vertical axis.
- Put the horizontal axis on a log scale with `plt.xscale("log")`.
- Show the plot.
@@start
import matplotlib.pyplot as plt

population = [120_000, 450_000, 900_000, 2_400_000, 5_900_000, 14_000_000]
stations = [4, 11, 19, 48, 140, 285]

# Draw the scatter plot


# Use a log scale


@@solution
import matplotlib.pyplot as plt

population = [120_000, 450_000, 900_000, 2_400_000, 5_900_000, 14_000_000]
stations = [4, 11, 19, 48, 140, 285]

# Draw the scatter plot
plt.scatter(population, stations)

# Use a log scale
plt.xscale("log")
plt.show()
@@check
ax = axes()
assert ax.collections, "Use `plt.scatter()` for this plot."
points = [tuple(p) for p in ax.collections[0].get_offsets()]
assert points[0] == (120000, 4), "Put `population` on the horizontal axis and `stations` on the vertical axis."
assert ax.get_xscale() == "log", "Set the horizontal axis to a log scale."
@@hint
Call `plt.xscale("log")` after `plt.scatter(...)` and before `plt.show()`.

@@code Build a histogram
A histogram divides the range of values into bins and counts how many fall into each. Too few bins hides the shape; too many shows noise.
@@do
- Draw a histogram of `waits` with `5` bins and show it.
- Draw it again with `12` bins and show it.
- Compare the two in the **Plots** tab.
@@start
import matplotlib.pyplot as plt

waits = [2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6, 6, 7, 8, 9,
         14, 15, 15, 16, 16, 16, 17, 17, 18, 19]

# 5 bins


# 12 bins

@@solution
import matplotlib.pyplot as plt

waits = [2, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6, 6, 7, 8, 9,
         14, 15, 15, 16, 16, 16, 17, 17, 18, 19]

# 5 bins
plt.hist(waits, bins=5)
plt.show()

# 12 bins
plt.hist(waits, bins=12)
plt.show()
@@check
axes()
import matplotlib.pyplot as plt
import sys
found = sys.modules["__main__"].figures
counts = [len(f.axes[0].patches) for f in found]
assert counts == [5, 12], "Show two separate histograms: 5 bins first, then 12."
@@hint
Pass `bins=5` to `plt.hist()`. Call `plt.show()` after each plot so the second starts fresh.

@@mcq Choose the right plot
You recorded how many minutes 800 people waited for a bus. You want to see whether most waits are short, and whether there is a second cluster of long waits. Which plot suits this best?
@@options
- [x] A histogram :: Right. It shows how one set of values is distributed.
- [ ] A line plot :: A line suggests an order, such as time. These 800 waits have none.
- [ ] A scatter plot :: A scatter plot compares two measures. You have only one.
- [ ] A line plot on a log scale :: Changing the scale does not help. There is no order to connect.

@@code Labels, title and ticks
A plot without labels makes the reader guess. `plt.yticks()` takes a list of positions and, if you like, a second list with the text to show there.
@@do
- Label the horizontal axis `Year` and the vertical axis `Riders`.
- Add the title `Metro riders`.
- Set the vertical ticks at `[0, 2, 4]` with the labels `["0", "2M", "4M"]`.
@@start
import matplotlib.pyplot as plt

year = [2018, 2019, 2020, 2021, 2022, 2023, 2024]
riders = [3.1, 3.4, 1.8, 2.1, 2.9, 3.5, 3.9]
plt.plot(year, riders)

# Add labels, a title and ticks


plt.show()
@@solution
import matplotlib.pyplot as plt

year = [2018, 2019, 2020, 2021, 2022, 2023, 2024]
riders = [3.1, 3.4, 1.8, 2.1, 2.9, 3.5, 3.9]
plt.plot(year, riders)

# Add labels, a title and ticks
plt.xlabel("Year")
plt.ylabel("Riders")
plt.title("Metro riders")
plt.yticks([0, 2, 4], ["0", "2M", "4M"])

plt.show()
@@check
ax = axes()
assert ax.get_xlabel() == "Year", "Label the horizontal axis `Year`."
assert ax.get_ylabel() == "Riders", "Label the vertical axis `Riders`."
assert ax.get_title() == "Metro riders", "Add the title `Metro riders`."
assert [t.get_text() for t in ax.get_yticklabels()] == ["0", "2M", "4M"], "Set the ticks with `plt.yticks([0, 2, 4], [\"0\", \"2M\", \"4M\"])`."
@@hint
The functions are `plt.xlabel()`, `plt.ylabel()`, `plt.title()` and `plt.yticks()`.

@@code Size and colour carry data
A scatter plot can show four measures at once: two positions, plus the size (`s`) and colour (`c`) of each dot. `alpha` makes dots see-through, from 0 to 1.
@@do
- Create `sizes`, an array with every value in `cups` divided by `2`.
- Draw a scatter plot of `price` against `rating`, with `s=sizes`, `c=colours` and `alpha=0.7`.
- Add a grid with `plt.grid(True)` and show the plot.
@@start
import numpy as np
import matplotlib.pyplot as plt

price = [6.5, 1.8, 4.2, 1.2, 7.0, 3.9]
rating = [4.6, 4.8, 4.4, 4.7, 4.9, 4.1]
cups = [340, 620, 280, 540, 90, 710]
colours = ["crimson", "crimson", "gold", "gold", "teal", "teal"]

sizes = ____

@@solution
import numpy as np
import matplotlib.pyplot as plt

price = [6.5, 1.8, 4.2, 1.2, 7.0, 3.9]
rating = [4.6, 4.8, 4.4, 4.7, 4.9, 4.1]
cups = [340, 620, 280, 540, 90, 710]
colours = ["crimson", "crimson", "gold", "gold", "teal", "teal"]

sizes = np.array(cups) / 2
plt.scatter(price, rating, s=sizes, c=colours, alpha=0.7)
plt.grid(True)
plt.show()
@@check
import numpy as np
want = np.array([340, 620, 280, 540, 90, 710]) / 2
var("sizes", want)
ax = axes()
assert ax.collections, "Draw the dots with `plt.scatter()`."
dots = ax.collections[0]
assert tuple(dots.get_offsets()[0]) == (6.5, 4.6), "Put `price` on the horizontal axis and `rating` on the vertical axis."
assert same(np.array(dots.get_sizes()), want), "Pass `s=sizes`."
assert len(dots.get_facecolors()) == 6, "Pass `c=colours`."
assert dots.get_alpha() == 0.7, "Pass `alpha=0.7`."
uses(r"plt\.grid\(", "Add a grid with `plt.grid(True)`.")
@@hint
Convert `cups` to an array before dividing. A plain list cannot be divided by a number.

@@chapter Dictionaries and pandas | Look things up by name instead of position.

@@read From lists to dictionaries
Two matching lists force you to find a position in one and use it in the other. A **dictionary** connects them directly: every **key** leads to a **value**.

```
capitals = {"Japan": "Tokyo", "Peru": "Lima"}
capitals["Peru"]              # 'Lima'
capitals["Kenya"] = "Nairobi" # add or change
"Peru" in capitals            # True
```

Keys must be unique and of a type that cannot change, such as strings and numbers.

pandas builds on this idea. A **DataFrame** is a table where every row and column has a label.
@@start
capitals = {"Japan": "Tokyo", "Peru": "Lima"}

print(capitals["Peru"])

capitals["Kenya"] = "Nairobi"
print(capitals)
print(capitals.keys())
print("Peru" in capitals)

@@code The trouble with two lists
First, the hard way: find a position in one list, then use it in the other. Then see how a dictionary fixes it.
@@do
- Store the index of `"Peru"` in `position`, using `.index()`.
- Use `position` to print Peru's currency from `currencies`.
- Create the dictionary `money` with the same three pairs.
- Print Peru's currency from `money`.
@@start
countries = ["Japan", "Peru", "Kenya"]
currencies = ["yen", "sol", "shilling"]

position = ____
print(____)

money = {____}
print(____)
@@solution
countries = ["Japan", "Peru", "Kenya"]
currencies = ["yen", "sol", "shilling"]

position = countries.index("Peru")
print(currencies[position])

money = {"Japan": "yen", "Peru": "sol", "Kenya": "shilling"}
print(money["Peru"])
@@check
var("position", 1)
var("money", {"Japan": "yen", "Peru": "sol", "Kenya": "shilling"})
uses(r"currencies\[\s*position\s*\]", "Use `position` as the index into `currencies`.")
uses(r"money\[", "Look Peru up in `money` with square brackets.")
printed("sol sol")
@@hint
Pairs look like `"Peru": "sol"` and are separated by commas.

@@code Update a dictionary
@@do
- Add the key `"Chile"` with the value `"peso"`.
- Correct the value for `"Japan"` to `"yen"`.
- Remove `"Atlantis"` with `del`.
- Print whether `"Chile"` is in `money`.
@@start
money = {"Japan": "yuan", "Peru": "sol", "Atlantis": "pearl"}

@@solution
money = {"Japan": "yuan", "Peru": "sol", "Atlantis": "pearl"}
money["Chile"] = "peso"
money["Japan"] = "yen"
del money["Atlantis"]
print("Chile" in money)
@@check
var("money", {"Japan": "yen", "Peru": "sol", "Chile": "peso"})
uses("Delete", "Remove `\"Atlantis\"` with `del`.")
uses(r"[\"']Chile[\"']\s+in\s+money", "Test for the key with `in`.")
printed("True")
@@hint
Adding and changing look the same: `money[key] = value`.

@@code Dictionaries inside dictionaries
A value can be another dictionary. Chain the brackets to reach inside.
@@do
- Print the capital of Peru.
- Create a dictionary `chile` with `"capital"` set to `"Santiago"` and `"population"` set to `19.6`.
- Add it to `atlas` under the key `"Chile"`.
@@start
atlas = {
    "Japan": {"capital": "Tokyo", "population": 123.3},
    "Peru": {"capital": "Lima", "population": 34.4},
}

@@solution
atlas = {
    "Japan": {"capital": "Tokyo", "population": 123.3},
    "Peru": {"capital": "Lima", "population": 34.4},
}
print(atlas["Peru"]["capital"])
chile = {"capital": "Santiago", "population": 19.6}
atlas["Chile"] = chile
@@check
printed("Lima")
uses(r"atlas\[.+?\]\[.+?\]", "Reach the capital with two pairs of brackets.")
c = {"capital": "Santiago", "population": 19.6}
var("chile", c)
assert var("atlas").get("Chile") == c, "Add `chile` to `atlas` under the key `\"Chile\"`."
@@hint
`atlas["Peru"]` is itself a dictionary, so `atlas["Peru"]["capital"]` works.

@@code Dictionary to DataFrame
Pass a dictionary of lists to `pd.DataFrame()`. The keys become column names. Set the row labels through `.index`.
@@do
- Import `pandas` as `pd`.
- Create a DataFrame `cafes` from `data`.
- Set its row labels to `labels`.
- Print `cafes`.
@@start
data = {
    "name": ["Tide & Bean", "Corner Kopi", "Slow Drip"],
    "price": [6.5, 1.8, 7.0],
    "rating": [4.6, 4.8, 4.9],
}
labels = ["SG1", "SG2", "JP1"]

@@solution
data = {
    "name": ["Tide & Bean", "Corner Kopi", "Slow Drip"],
    "price": [6.5, 1.8, 7.0],
    "rating": [4.6, 4.8, 4.9],
}
labels = ["SG1", "SG2", "JP1"]

import pandas as pd
cafes = pd.DataFrame(data)
cafes.index = labels
print(cafes)
@@check
import pandas as pd
frame = var("cafes")
assert isinstance(frame, pd.DataFrame), "`cafes` should be a DataFrame."
assert list(frame.columns) == ["name", "price", "rating"], "Create `cafes` from `data`."
assert list(frame.index) == ["SG1", "SG2", "JP1"], "Set `cafes.index` to `labels`."
printed("Tide & Bean")
@@hint
`pd.DataFrame(data)` makes the table. Then assign: `cafes.index = labels`.

@@code CSV to DataFrame
Most tables arrive as files. `pd.read_csv()` reads one straight into a DataFrame. If the first column holds the row labels, say so with `index_col=0`.

The file `cafes.csv` is ready for you.
@@do
- Read `cafes.csv` into `cafes`, using the first column as row labels.
- Print the first three rows with `.head(3)`.
@@start
import pandas as pd

cafes = ____

@@solution
import pandas as pd

cafes = pd.read_csv("cafes.csv", index_col=0)
print(cafes.head(3))
@@check
import pandas as pd
frame = var("cafes")
assert isinstance(frame, pd.DataFrame), "`cafes` should be a DataFrame."
assert list(frame.index)[:2] == ["SG1", "SG2"], "Use `index_col=0` so the codes become row labels."
assert len(frame) == 8, "Keep every row in `cafes`. Only print the first three."
printed("Rimba Roasters")
assert "Kopitiam Jaya" not in output, "Print only the first three rows with `.head(3)`."
@@hint
Pass two arguments: the file name in quotes and `index_col=0`.

@@code Columns with square brackets
Single brackets give one column as a **Series**. Double brackets give a **DataFrame**, because the inner pair is a list of column names.

```
cafes["price"]              # Series
cafes[["name", "price"]]    # DataFrame
cafes[0:2]                  # the first two rows
```

`cafes` is already loaded.
@@setup
import pandas as pd
cafes = pd.read_csv("cafes.csv", index_col=0)
@@do
- Store the `city` column as a Series in `cities`.
- Store `name` and `rating` as a DataFrame in `ratings`.
- Print the 3rd, 4th and 5th rows of `cafes`.
@@start
cities = ____
ratings = ____

@@solution
cities = cafes["city"]
ratings = cafes[["name", "rating"]]
print(cafes[2:5])
@@check
c = ns["cafes"]
var("cities", c["city"], "`cities` should be a Series. Use single brackets.")
var("ratings", c[["name", "rating"]], "`ratings` should be a DataFrame with `name` and `rating`. Use double brackets.")
printed("Slow Drip")
assert "Corner Kopi" not in output and "Platform 9" not in output, "Print rows 3 to 5 only. Remember that counting starts at 0."
@@hint
The 3rd row has position 2, and a slice stops before its end: `[2:5]`.

@@code Rows and columns with loc and iloc
`.loc` selects by label, `.iloc` by position. Both take rows first and columns second.

```
cafes.loc["SG1", "price"]
cafes.loc[["SG1", "JP1"], ["name", "price"]]
cafes.iloc[0, 1]
```

`cafes` is already loaded.
@@setup
import pandas as pd
cafes = pd.read_csv("cafes.csv", index_col=0)
@@do
- Use `.loc` to store the rating of `JP1` in `drip`.
- Use `.loc` to store the `name` and `price` of `MY1` and `MY2` as a DataFrame in `malaysia`.
- Use `.iloc` to store the first two rows, with every column, in `top`.
@@start
drip = ____
malaysia = ____
top = ____

print(drip)
print(malaysia)
print(top)
@@solution
drip = cafes.loc["JP1", "rating"]
malaysia = cafes.loc[["MY1", "MY2"], ["name", "price"]]
top = cafes.iloc[:2, :]

print(drip)
print(malaysia)
print(top)
@@check
c = ns["cafes"]
var("drip", c.loc["JP1", "rating"])
var("malaysia", c.loc[["MY1", "MY2"], ["name", "price"]], "`malaysia` should hold rows `MY1` and `MY2` with the columns `name` and `price`.")
var("top", c.iloc[:2], "`top` should hold the first two rows with every column.")
uses(r"\.iloc\[", "Use `.iloc` for the first two rows.")
@@hint
Give `.loc` two lists: one with row labels and one with column names.

@@chapter Logic, control flow and filtering | Compare values, combine conditions and choose what runs.

@@read True, False and decisions
Comparisons give a boolean: `==`, `!=`, `<`, `<=`, `>`, `>=`. Combine them with `and`, `or` and `not`.

```
age = 25
18 <= age and age < 65     # True
```

An `if` statement runs its indented block only when the condition is `True`. Python tries each `elif` in turn and stops at the first match. `else` catches the rest.

NumPy arrays and pandas columns need different operators. Use `&` and `|`, with parentheses around each comparison.

```
df[(df["price"] > 2) & (df["rating"] > 4.5)]
```
@@start
temperature = 31

if temperature > 35:
    print("Stay inside")
elif temperature > 28:
    print("Bring water")
else:
    print("Lovely day")

print(temperature > 28 and temperature < 35)

@@mcq Order of comparison
What does this print?

```
print("apple" < "banana", "Zoo" < "apple", 3 == 3.0)
```
@@output
@@options
- [x] `True True True` :: Right. Text compares alphabetically, but capitals come before lower case. `3 == 3.0` compares values, not types.
- [ ] `True False True` :: Capital letters come before every lower case letter, so `"Zoo" < "apple"` is `True`.
- [ ] `True True False` :: An int and a float with the same value are equal.
- [ ] `False True True` :: `a` comes before `b`, so `"apple" < "banana"` is `True`.

@@code Combine conditions
A ride is open to people who are at least 120 cm tall and between 8 and 65 years old, including both ends.
@@do
- Store in `tall_enough` whether `height` is at least `120`.
- Store in `right_age` whether `age` is from `8` to `65`. Use `and`.
- Store in `can_ride` whether both are true.
- Store in `turned_away` the opposite of `can_ride`. Use `not`.
@@start
height = 134
age = 7

tall_enough = ____
right_age = ____
can_ride = ____
turned_away = ____

print(tall_enough, right_age, can_ride, turned_away)
@@solution
height = 134
age = 7

tall_enough = height >= 120
right_age = age >= 8 and age <= 65
can_ride = tall_enough and right_age
turned_away = not can_ride

print(tall_enough, right_age, can_ride, turned_away)
@@check
var("tall_enough", True)
var("right_age", False)
var("can_ride", False)
var("turned_away", True)
uses("And", "Combine conditions with `and`.")
uses("Not", "Use `not` for `turned_away`.")
@@hint
"At least 120" means `>= 120`.

@@code Compare arrays
`and` does not work on arrays. Use `np.logical_and()`, `np.logical_or()` or the `&` and `|` operators.
@@do
- Create `mild`, `True` where `temps` is above `20` and below `28`.
- Create `extreme`, `True` where `temps` is below `10` or above `33`.
- Print the temperatures that are mild.
@@start
import numpy as np
temps = np.array([8, 22, 35, 27, 19, 25, 31])

mild = ____
extreme = ____

@@solution
import numpy as np
temps = np.array([8, 22, 35, 27, 19, 25, 31])

mild = np.logical_and(temps > 20, temps < 28)
extreme = np.logical_or(temps < 10, temps > 33)
print(temps[mild])
@@check
import numpy as np
t = np.array([8, 22, 35, 27, 19, 25, 31])
var("mild", (t > 20) & (t < 28))
var("extreme", (t < 10) | (t > 33))
printed("[22 27 25]")
@@hint
`np.logical_and(first_condition, second_condition)`. Select with `temps[mild]`.

@@code if, elif, else
Parcel prices depend on weight. Anything over 20 kg goes by freight.
@@do
- If `weight` is above `20`, set `service` to `"freight"`.
- Otherwise, if it is above `5`, set `service` to `"parcel"`.
- Otherwise, set `service` to `"letter"`.
- Your code should work for any weight, so test it with a few values.
@@start
weight = 12.5

# Choose the service


print(service)
@@solution
weight = 12.5

# Choose the service
if weight > 20:
    service = "freight"
elif weight > 5:
    service = "parcel"
else:
    service = "letter"

print(service)
@@check
import re
uses("If", "Use an `if` statement.")
var("service")
assert re.search(r"^weight\s*=.*$", code, re.M), "Keep the line that sets `weight`."
for w, want in ((30, "freight"), (20, "parcel"), (12.5, "parcel"), (5, "letter"), (1, "letter")):
    space = {"__name__": "__main__"}
    shows(lambda: exec(re.sub(r"^weight\s*=.*$", f"weight = {w}", code, flags=re.M), space))
    assert space.get("service") == want, f"With `weight = {w}`, `service` should be `{want!r}`, but it was `{space.get('service')!r}`."
@@hint
Test the largest weight first. `elif` is only reached when the `if` was `False`.

@@code Filter a DataFrame
Filtering takes three steps: select a column, compare it, and use the result inside square brackets.

`cafes` is already loaded.
@@setup
import pandas as pd
cafes = pd.read_csv("cafes.csv", index_col=0)
@@do
- Store the `cups_per_day` column in `cups`.
- Create `busy`, a boolean Series that is `True` where `cups` is above `500`.
- Use `busy` to store the matching rows in `busy_cafes`, and print it.
@@start
cups = ____
busy = ____
busy_cafes = ____

@@solution
cups = cafes["cups_per_day"]
busy = cups > 500
busy_cafes = cafes[busy]
print(busy_cafes)
@@check
c = ns["cafes"]
var("cups", c["cups_per_day"], "`cups` should be the `cups_per_day` column.")
var("busy", c["cups_per_day"] > 500, "`busy` should compare `cups` with `500`.")
var("busy_cafes", c[c["cups_per_day"] > 500], "`busy_cafes` should hold the rows where `busy` is `True`.")
printed("Bar Aurora")
@@hint
The last step is `cafes[busy]`.

@@code Filter on two conditions
Now in a single line, with two conditions at once.

`cafes` is already loaded.
@@setup
import pandas as pd
cafes = pd.read_csv("cafes.csv", index_col=0)
@@do
- Store in `bargains` every row with a `price` below `3` **and** a `rating` of at least `4.5`.
- Print only the `name` column of `bargains`.
@@start
bargains = ____

@@solution
bargains = cafes[(cafes["price"] < 3) & (cafes["rating"] >= 4.5)]
print(bargains["name"])
@@check
c = ns["cafes"]
var("bargains", c[(c["price"] < 3) & (c["rating"] >= 4.5)], "`bargains` should have three rows: price below 3 and rating of at least 4.5.")
printed("Corner Kopi")
assert "Naples" not in output, "Print only the `name` column."
@@hint
Put parentheses around each comparison and join them with `&`.

@@chapter Loops | Repeat work over numbers, lists, dictionaries and tables.

@@read while and for
A `while` loop repeats as long as its condition is `True`. Something inside must eventually make it `False`, or it never ends.

```
fuel = 10
while fuel > 0:
    fuel = fuel - 3
```

A `for` loop visits each item once and stops by itself.

```
for city in ["Oslo", "Lima"]:
    print(city)
```

What you loop over decides the form:

- A list with positions: `for i, item in enumerate(items):`
- A dictionary: `for key, value in d.items():`
- A 2D array: `for x in np.nditer(array):`
- A DataFrame: `for label, row in df.iterrows():`

If a loop runs for more than 10 seconds here, it is stopped for you.
@@start
fuel = 10
while fuel > 0:
    print("fuel:", fuel)
    fuel = fuel - 3

for city in ["Oslo", "Lima"]:
    print(city)

@@mcq Count the prints
How many lines does this print?

```
n = 40
while n > 5:
    n = n / 2
    print(n)
```
@@options
- [x] 3 :: Right: `20.0`, `10.0` and `5.0`. Then `5.0 > 5` is `False`.
- [ ] 2 :: The loop also runs when `n` is `10.0`, and prints `5.0`.
- [ ] 4 :: After printing `5.0` the condition `5.0 > 5` is `False`, so it stops.
- [ ] It never stops :: `n` halves on every pass, so it does drop to 5.

@@code Correct course with while
A boat is off course by some number of degrees. Each pass of the loop corrects by one degree, in whichever direction is needed.
@@do
- Loop while `offset` is not equal to `0`.
- Inside, if `offset` is above `0`, subtract `1`. Otherwise add `1`.
- Print `offset` on every pass, after changing it.
@@start
offset = -4

@@solution
offset = -4
while offset != 0:
    if offset > 0:
        offset = offset - 1
    else:
        offset = offset + 1
    print(offset)
@@check
uses("While", "Use a `while` loop.")
uses("If", "Use `if` and `else` inside the loop.")
var("offset", 0)
printed("-3 -2 -1 0")
import re
space = {"__name__": "__main__"}
got = shows(lambda: exec(re.sub(r"^offset\s*=.*$", "offset = 2", code, count=1, flags=re.M), space))
assert got.split() == ["1", "0"], "Your loop should also work when `offset` starts above 0. Try `offset = 2`."
@@hint
Indent the `if` inside the `while`, and indent the body of the `if` once more.

@@code Loop with positions
`enumerate()` gives you the index and the value on every pass.
@@do
- Loop over `finishers` with `enumerate()`.
- Print one line per person, such as `1. Amara`. Start counting at 1, not 0.
@@start
finishers = ["Amara", "Bo", "Chidi"]

@@solution
finishers = ["Amara", "Bo", "Chidi"]
for index, name in enumerate(finishers):
    print(str(index + 1) + ". " + name)
@@check
uses("For", "Use a `for` loop.")
uses(r"enumerate\(", "Use `enumerate()` to get the positions.")
printed("1. Amara 2. Bo 3. Chidi")
@@hint
`index` starts at 0, so print `index + 1`. Or call `enumerate(finishers, start=1)`.

@@code Loop over a list of lists
@@do
- Loop over `rooms`.
- Print one line per room, such as `The kitchen is 11.5 square metres`.
@@start
rooms = [["kitchen", 11.5],
         ["bedroom", 14.2],
         ["bathroom", 5.0]]

@@solution
rooms = [["kitchen", 11.5],
         ["bedroom", 14.2],
         ["bathroom", 5.0]]
for room in rooms:
    print("The " + room[0] + " is " + str(room[1]) + " square metres")
@@check
uses("For", "Use a `for` loop.")
printed("The kitchen is 11.5 square metres The bedroom is 14.2 square metres The bathroom is 5.0 square metres")
@@hint
Each `room` is a list. `room[0]` is the name and `room[1]` is the size.

@@code Loop over a dictionary and an array
@@do
- Loop over `money` with `.items()` and print lines such as `Peru uses the sol`.
- Loop over every single number in the 2D array `grid` with `np.nditer()` and print each one.
@@start
import numpy as np
money = {"Japan": "yen", "Peru": "sol"}
grid = np.array([[1, 2], [3, 4]])

@@solution
import numpy as np
money = {"Japan": "yen", "Peru": "sol"}
grid = np.array([[1, 2], [3, 4]])

for country, currency in money.items():
    print(country + " uses the " + currency)

for number in np.nditer(grid):
    print(number)
@@check
uses(r"\.items\(\)", "Loop over the dictionary with `.items()`.")
printed("Japan uses the yen Peru uses the sol")
uses(r"np\.nditer\(", "Loop over the array with `np.nditer()`.")
printed("1 2 3 4")
@@hint
`.items()` gives two values per pass, so use two loop variables.

@@code Loop over a DataFrame
`.iterrows()` gives the row label and the row itself, as a Series. You can also calculate a new column without any loop, which is much faster.

`cafes` is already loaded.
@@setup
import pandas as pd
cafes = pd.read_csv("cafes.csv", index_col=0)
@@do
- Loop over `cafes` and print lines such as `SG1: 340`, using the label and `cups_per_day`.
- After the loop, add a column `income` that is `cups_per_day` times `price`. Do this without a loop.
- Add a column `shout` with every name in capitals, using `.apply(str.upper)`.
@@start
for label, row in ____:
    print(____)

cafes["income"] = ____
cafes["shout"] = ____
print(cafes[["shout", "income"]])
@@solution
for label, row in cafes.iterrows():
    print(label + ": " + str(row["cups_per_day"]))

cafes["income"] = cafes["cups_per_day"] * cafes["price"]
cafes["shout"] = cafes["name"].apply(str.upper)
print(cafes[["shout", "income"]])
@@check
printed("SG1: 340 SG2: 620")
printed("BR1: 410")
c = var("cafes")
assert "income" in c and same(list(c["income"]), list(c["cups_per_day"] * c["price"])), "`income` should be `cups_per_day` times `price`."
assert "shout" in c and list(c["shout"]) == [n.upper() for n in c["name"]], "`shout` should hold the names in capitals."
@@hint
`cafes["name"].apply(str.upper)` calls `str.upper` on each name.

@@chapter Case study: the coffee cart | Use random numbers to estimate your odds of making a profit.

@@read The question
You are thinking of running a coffee cart for 30 days. You start with 100 dollars. Each morning the weather decides your day:

- Rain (about 3 days in 10): you lose 40 dollars.
- Cloud (about 4 in 10): you earn 20 dollars.
- Sun (about 3 in 10): you earn between 30 and 80 dollars.

What are the odds of ending with at least 700 dollars? You could work it out on paper, but it is easier to **simulate** it: play the 30 days thousands of times and count.

Python's random numbers come from a generator. Give it a **seed** and you get the same "random" numbers every time, which makes your work repeatable.

```
import numpy as np
rng = np.random.default_rng(7)
rng.random()          # a float from 0 up to 1
rng.integers(1, 7)    # a whole number from 1 to 6
```
@@start
import numpy as np

rng = np.random.default_rng(7)
print(rng.random())
print(rng.integers(1, 7))

# Change the seed and run again. Then put it back to 7.

@@code Roll the weather
@@do
- Create a generator `rng` with the seed `7`.
- Store one random float in `sky`, using `rng.random()`.
- Then store a random whole number from `30` to `80`, **including** 80, in `sunny_sales`.
@@start
import numpy as np

rng = ____
sky = ____
sunny_sales = ____

print(sky, sunny_sales)
@@solution
import numpy as np

rng = np.random.default_rng(7)
sky = rng.random()
sunny_sales = rng.integers(30, 81)

print(sky, sunny_sales)
@@check
import numpy as np
r = np.random.default_rng(7)
var("rng")
var("sky", r.random(), "`sky` should be the first `rng.random()` after seeding with 7.")
assert int(var("sunny_sales")) == int(r.integers(30, 81)), "`sunny_sales` should come from `rng.integers(30, 81)`. The upper limit is left out, so use 81."
@@hint
`rng.integers(low, high)` never returns `high` itself.

@@code One day at the cart
Turn the random number into money. Because `sky` is spread evenly between 0 and 1, the test `sky < 0.3` is true about 30% of the time.
@@do
- If `sky` is below `0.3`, subtract `40` from `cash`.
- Otherwise, if `sky` is below `0.7`, add `20`.
- Otherwise, add `rng.integers(30, 81)`.
@@start
import numpy as np
rng = np.random.default_rng(12)

cash = 100
sky = rng.random()

# Update cash


print(sky, cash)
@@solution
import numpy as np
rng = np.random.default_rng(12)

cash = 100
sky = rng.random()

# Update cash
if sky < 0.3:
    cash = cash - 40
elif sky < 0.7:
    cash = cash + 20
else:
    cash = cash + rng.integers(30, 81)

print(sky, cash)
@@check
import re
import numpy as np
uses("If", "Use `if`, `elif` and `else`.")
for seed in (12, 1, 2, 3, 4, 5, 6):
    r = np.random.default_rng(seed)
    s = r.random()
    want = 60 if s < 0.3 else 120 if s < 0.7 else 100 + r.integers(30, 81)
    space = {"__name__": "__main__"}
    changed = re.sub(r"default_rng\(\s*12\s*\)", f"default_rng({seed})", code)
    shows(lambda: exec(changed, space))
    assert space.get("cash") == want, f"When `sky` is {s:.2f}, `cash` should be {want}, but it was {space.get('cash')}."
@@hint
The middle case only needs `elif sky < 0.7`, because anything below 0.3 was already handled.

@@code Thirty days
Now repeat the day 30 times and keep the history. The cart cannot owe money: when `cash` would go below zero, it stays at zero. `max(0, value)` does exactly that.
@@do
- Loop 30 times with `range(30)`.
- In the rain, set `cash` to `max(0, cash - 40)`.
- After each day, append `cash` to `history`.
- Draw `history` as a line plot and show it.
@@start
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(7)

cash = 100
history = [cash]

for day in ____:
    sky = rng.random()
    if sky < 0.3:
        cash = ____
    elif sky < 0.7:
        cash = cash + 20
    else:
        cash = cash + rng.integers(30, 81)
    ____

# Plot history

@@solution
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(7)

cash = 100
history = [cash]

for day in range(30):
    sky = rng.random()
    if sky < 0.3:
        cash = max(0, cash - 40)
    elif sky < 0.7:
        cash = cash + 20
    else:
        cash = cash + rng.integers(30, 81)
    history.append(cash)

# Plot history
plt.plot(history)
plt.show()
@@check
import numpy as np
r = np.random.default_rng(7)
cash, h = 100, [100]
for _ in range(30):
    s = r.random()
    cash = max(0, cash - 40) if s < 0.3 else cash + 20 if s < 0.7 else cash + r.integers(30, 81)
    h.append(cash)
mine = [int(v) for v in var("history")]
assert len(mine) == 31, f"`history` should have 31 values: the start plus 30 days. Yours has {len(mine)}."
assert mine == [int(v) for v in h], "The values in `history` are not right. Check the rain case and append once per day."
uses(r"max\(", "Use `max(0, ...)` so `cash` never goes below zero.")
ax = axes("Plot `history` with `plt.plot()`.")
assert ax.lines and len(ax.lines[0].get_ydata()) == 31, "Plot `history` with `plt.plot()`."
@@hint
Inside the loop, the last line is `history.append(cash)`, at the same indentation as the `if`.

@@code What are the odds?
One month proves little. Run 1000 of them and look at where they end.
@@do
- Write an outer loop that runs `1000` times. In each pass, start again with `cash = 100` and play 30 days.
- After each month, append the final `cash` to `endings`.
- Draw a histogram of `endings` with 20 bins and show it.
- Store the share of months that end with at least `700` in `odds`. Print it.
@@start
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(7)

endings = []
for month in ____:
    cash = 100
    for day in range(30):
        sky = rng.random()
        if sky < 0.3:
            cash = max(0, cash - 40)
        elif sky < 0.7:
            cash = cash + 20
        else:
            cash = cash + rng.integers(30, 81)
    ____

# Histogram


# Share of months with at least 700
odds = ____
print(odds)
@@solution
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(7)

endings = []
for month in range(1000):
    cash = 100
    for day in range(30):
        sky = rng.random()
        if sky < 0.3:
            cash = max(0, cash - 40)
        elif sky < 0.7:
            cash = cash + 20
        else:
            cash = cash + rng.integers(30, 81)
    endings.append(cash)

# Histogram
plt.hist(endings, bins=20)
plt.show()

# Share of months with at least 700
odds = np.mean(np.array(endings) >= 700)
print(odds)
@@check
import numpy as np
e = var("endings")
assert len(e) == 1000, f"`endings` should have 1000 values, one per month. Yours has {len(e)}."
assert 350 < np.mean(e) < 550, "The endings look off. Reset `cash` to 100 at the start of every month."
ax = axes("Draw the histogram with `plt.hist()`.")
assert len(ax.patches) == 20, "Use `bins=20` for the histogram."
var("odds", float(np.mean(np.array(e) >= 700)), "`odds` should be the share of `endings` that are at least 700, between 0 and 1.")
@@hint
Turn `endings` into an array and compare: `np.array(endings) >= 700`. The mean of booleans is the share that are `True`.
