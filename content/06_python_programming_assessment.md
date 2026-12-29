title: Python Programming
type: assessment
blurb: 15 questions that get harder or easier as you answer. You get a score from 0 to 200 and advice on what to study next.
level: All levels
snake: Assessment
colors: #20313c #f4c542 #d6453d

@@chapter Types and text

@@mcq Whole division
What does this print?

```
print(17 // 5, 17 % 5)
```
@@meta
level: 1
skill: Types and text
@@output
@@options
- [x] `3 2` :: `//` divides and rounds down. `%` gives the remainder.
- [ ] `3.4 2` :: `//` gives a whole number here. `/` would give 3.4.
- [ ] `4 2`
- [ ] `3 0.4`

@@mcq Text times number
What does this print?

```
print("3" * 3)
```
@@meta
level: 1
skill: Types and text
@@output
@@options
- [x] `333` :: Multiplying a string repeats it.
- [ ] `9`
- [ ] `3 3 3`
- [ ] `TypeError`

@@mcq Slice a string
What does this print?

```
word = "python"
print(word[1:4], word[::-1])
```
@@meta
level: 2
skill: Types and text
@@output
@@options
- [x] `yth nohtyp` :: The slice covers indexes 1 to 3, and a step of -1 goes backwards.
- [ ] `pyt nohtyp`
- [ ] `ytho nohtyp`
- [ ] `yth n`

@@code Format a price
@@do
- Write `label(name, price)`, which returns text such as `Tea: $2.50`, always with two decimals.
@@start
def label(name, price):
    ____

print(label("Tea", 2.5))
@@solution
def label(name, price):
    return f"{name}: ${price:.2f}"

print(label("Tea", 2.5))
@@check
returns("label", ["Tea", 2.5], "Tea: $2.50")
returns("label", ["Rice", 11], "Rice: $11.00")
@@meta
level: 3
skill: Types and text

@@mcq Truth values
What does this print?

```
print(bool("False"), bool([]), bool(0.0), 0 or "x")
```
@@meta
level: 4
skill: Types and text
@@output
@@options
- [x] `True False False x` :: Any text that is not empty is true, even "False". `or` returns the first true operand.
- [ ] `False False False x`
- [ ] `True False False True`
- [ ] `True True False x`

@@mcq Same or equal
What does this print?

```
a = [1, 2]
b = a[:]
print(a == b, a is b, 0.1 + 0.2 == 0.3)
```
@@meta
level: 5
skill: Types and text
@@output
@@options
- [x] `True False False` :: A slice copies the list, so it is equal but not the same object. Floats are approximate, so the sum is not exactly 0.3.
- [ ] `True True False`
- [ ] `True False True`
- [ ] `False False False`

@@chapter Data structures

@@mcq Last item
Which expression gives the last item of a list called `items`?
@@meta
level: 1
skill: Data structures
@@options
- [x] `items[-1]` :: Negative indexes count from the end.
- [ ] `items[len(items)]` :: Indexes stop at `len(items) - 1`, so this raises an IndexError.
- [ ] `items.last()`
- [ ] `items[0]`

@@mcq A missing key
`ages = {"Ana": 30}`. Which line gives `0` instead of an error when the name is missing?
@@meta
level: 2
skill: Data structures
@@options
- [x] `ages.get("Ben", 0)` :: `.get()` takes a default for missing keys.
- [ ] `ages["Ben"] or 0` :: The lookup raises a KeyError before `or` is reached.
- [ ] `ages.find("Ben", 0)`
- [ ] `ages["Ben", 0]`

@@code Remove duplicates
@@do
- Write `unique(items)`, which returns a list without repeats and keeps the order in which items first appear.
@@start
def unique(items):
    ____

print(unique([3, 1, 3, 2, 1]))
@@solution
def unique(items):
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result

print(unique([3, 1, 3, 2, 1]))
@@check
returns("unique", [[3, 1, 3, 2, 1]], [3, 1, 2])
returns("unique", [["b", "a", "b"]], ["b", "a"])
returns("unique", [[]], [])
@@meta
level: 3
skill: Data structures

@@mcq Keys of a dictionary
Which of these **cannot** be a dictionary key?
@@meta
level: 3
skill: Data structures
@@options
- [x] `[1, 2]` :: Keys must be hashable. A list can change, so it is not.
- [ ] `(1, 2)`
- [ ] `None`
- [ ] `3.5`

@@code Group by first letter
@@do
- Write `group(words)`, which returns a dictionary from each first letter to the list of words that start with it, in their original order.
@@start
def group(words):
    ____

print(group(["ant", "bee", "ape"]))
@@solution
def group(words):
    groups = {}
    for word in words:
        groups.setdefault(word[0], []).append(word)
    return groups

print(group(["ant", "bee", "ape"]))
@@check
returns("group", [["ant", "bee", "ape"]], {"a": ["ant", "ape"], "b": ["bee"]})
returns("group", [[]], {})
assert isinstance(ns["group"](["x"]), dict)
@@meta
level: 4
skill: Data structures

@@mcq Nested lists
What does this print?

```
grid = [[0] * 2] * 2
grid[0][0] = 5
print(grid)
```
@@meta
level: 5
skill: Data structures
@@output
@@options
- [x] `[[5, 0], [5, 0]]` :: `* 2` repeats a reference to the same inner list, so both rows change.
- [ ] `[[5, 0], [0, 0]]`
- [ ] `[[5, 5], [0, 0]]`
- [ ] `[[5, 0, 5, 0]]`

@@chapter Control flow

@@mcq How many times
How many times does the body of this loop run?

```
for i in range(2, 10, 3):
    print(i)
```
@@meta
level: 1
skill: Control flow
@@options
- [x] 3 :: It runs for 2, 5 and 8.
- [ ] 8
- [ ] 2
- [ ] 4

@@mcq First match
What does this print?

```
x = 15
if x > 5:
    print("A")
elif x > 10:
    print("B")
else:
    print("C")
```
@@meta
level: 2
skill: Control flow
@@output
@@options
- [x] `A` :: Only the first true branch runs.
- [ ] `B`
- [ ] `A B`
- [ ] `C`

@@code Sum until zero
@@do
- Write `total_until_zero(numbers)`, which adds the numbers up to the first `0` and ignores everything after it.
@@start
def total_until_zero(numbers):
    ____

print(total_until_zero([4, 3, 0, 9]))
@@solution
def total_until_zero(numbers):
    total = 0
    for n in numbers:
        if n == 0:
            break
        total += n
    return total

print(total_until_zero([4, 3, 0, 9]))
@@check
returns("total_until_zero", [[4, 3, 0, 9]], 7)
returns("total_until_zero", [[1, 2]], 3)
returns("total_until_zero", [[0, 5]], 0)
@@meta
level: 3
skill: Control flow

@@mcq Comprehension
What does this print?

```
print([n * n for n in range(6) if n % 2])
```
@@meta
level: 3
skill: Control flow
@@output
@@options
- [x] `[1, 9, 25]` :: `n % 2` is 1, which counts as true, for odd numbers.
- [ ] `[0, 4, 16]`
- [ ] `[1, 3, 5]`
- [ ] `[1, 9, 25, 36]`

@@mcq Loop with else
What does this print?

```
for n in [1, 3, 5]:
    if n == 4:
        break
else:
    print("done")
```
@@meta
level: 4
skill: Control flow
@@output
@@options
- [x] `done` :: The `else` of a loop runs when the loop ends without `break`.
- [ ] Nothing
- [ ] `SyntaxError`
- [ ] `done done done`

@@mcq Finally wins
What does this print?

```
def f():
    try:
        return "try"
    finally:
        print("finally", end=" ")

print(f())
```
@@meta
level: 5
skill: Control flow
@@output
@@options
- [x] `finally try` :: `finally` runs before the function actually returns.
- [ ] `try finally`
- [ ] `try`
- [ ] `finally None`

@@chapter Functions

@@mcq No return
What does this print?

```
def add(a, b):
    a + b

print(add(2, 3))
```
@@meta
level: 1
skill: Functions
@@output
@@options
- [x] `None` :: Without `return`, a function gives back `None`.
- [ ] `5`
- [ ] `a + b`
- [ ] `TypeError`

@@code Default argument
@@do
- Write `greet(name, greeting="Hello")`, which returns text such as `Hello, Ada!`
@@start
def greet(____):
    ____

print(greet("Ada"))
@@solution
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ada"))
@@check
returns("greet", ["Ada"], "Hello, Ada!")
returns("greet", ["Bo", "Hi"], "Hi, Bo!")
@@meta
level: 2
skill: Functions

@@mcq Scope
What does this print?

```
x = 1

def change():
    x = 2

change()
print(x)
```
@@meta
level: 3
skill: Functions
@@output
@@options
- [x] `1` :: Assigning inside a function creates a local variable. The outer `x` is untouched.
- [ ] `2`
- [ ] `None`
- [ ] `UnboundLocalError`

@@mcq Star arguments
What does this print?

```
def f(first, *rest, sep="-"):
    return sep.join(rest)

print(f("a", "b", "c", sep="+"))
```
@@meta
level: 4
skill: Functions
@@output
@@options
- [x] `b+c` :: `first` takes "a", `rest` collects the other positional arguments, and `sep` is given by name.
- [ ] `a+b+c`
- [ ] `b-c`
- [ ] `TypeError`

@@code Sort by a key
@@do
- Write `rank(players)`. It takes a list of `(name, score)` tuples and returns the names sorted by score from high to low. For equal scores, sort by name from A to Z.
@@start
def rank(players):
    ____

print(rank([("Bo", 5), ("Al", 5), ("Cy", 9)]))
@@solution
def rank(players):
    return [name for name, score in sorted(players, key=lambda p: (-p[1], p[0]))]

print(rank([("Bo", 5), ("Al", 5), ("Cy", 9)]))
@@check
returns("rank", [[("Bo", 5), ("Al", 5), ("Cy", 9)]], ["Cy", "Al", "Bo"])
returns("rank", [[("Z", 1), ("Y", 2)]], ["Y", "Z"])
@@meta
level: 4
skill: Functions

@@mcq Late binding
What does this print?

```
tasks = [lambda: i for i in range(3)]
print([task() for task in tasks])
```
@@meta
level: 5
skill: Functions
@@output
@@options
- [x] `[2, 2, 2]` :: Each lambda looks `i` up when it is called. By then the loop has finished and `i` is 2.
- [ ] `[0, 1, 2]`
- [ ] `[3, 3, 3]`
- [ ] `NameError`

@@chapter Classes and objects

@@mcq What is self
In a method such as `def bark(self):`, what is `self`?
@@meta
level: 1
skill: Classes and objects
@@options
- [x] The object the method was called on :: In `rex.bark()`, `self` is `rex`.
- [ ] The class itself :: That is `cls`, in a class method.
- [ ] A copy of the object
- [ ] A keyword that makes the method private

@@code A counter class
@@do
- Write a class `Counter` with an attribute `count` that starts at 0, and a method `click()` that adds 1.
@@start
class Counter:
    ____

c = Counter()
c.click()
print(c.count)
@@solution
class Counter:
    def __init__(self):
        self.count = 0

    def click(self):
        self.count += 1

c = Counter()
c.click()
print(c.count)
@@check
a, b = var("Counter")(), var("Counter")()
a.click(); a.click()
assert a.count == 2 and b.count == 0
@@meta
level: 2
skill: Classes and objects

@@mcq Overriding
What does this print?

```
class Animal:
    def sound(self):
        return "..."

class Cat(Animal):
    def sound(self):
        return super().sound() + "meow"

print(Cat().sound())
```
@@meta
level: 3
skill: Classes and objects
@@output
@@options
- [x] `...meow` :: `super().sound()` runs the parent's version, and the child adds to it.
- [ ] `meow`
- [ ] `...`
- [ ] `RecursionError`

@@mcq Printing objects
You define `__repr__` but not `__str__`. What does `print(obj)` show?
@@meta
level: 3
skill: Classes and objects
@@options
- [x] The result of `__repr__` :: `str()` falls back to `__repr__`.
- [ ] An empty line
- [ ] The memory address of the object
- [ ] It raises an AttributeError

@@code A guarded attribute
@@do
- Write a class `Circle` that takes `radius`. Make `radius` a property whose setter raises a `ValueError` for negative values. The constructor must refuse negative values as well.
@@start
class Circle:
    ____

c = Circle(2)
c.radius = 5
print(c.radius)
@@solution
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("radius cannot be negative")
        self._radius = value

c = Circle(2)
c.radius = 5
print(c.radius)
@@check
C = var("Circle")
assert isinstance(C.__dict__.get("radius"), property)
c = C(1); c.radius = 3
assert c.radius == 3
raises(lambda: setattr(c, "radius", -1), ValueError, "Negative radius")
raises(lambda: C(-1), ValueError, "Negative radius")
@@meta
level: 4
skill: Classes and objects

@@mcq Method resolution
What does this print?

```
class A:
    def who(self): return "A"
class B(A):
    def who(self): return "B" + super().who()
class C(A):
    def who(self): return "C" + super().who()
class D(B, C):
    pass

print(D().who())
```
@@meta
level: 5
skill: Classes and objects
@@output
@@options
- [x] `BCA` :: The lookup order of `D` is D, B, C, A. `super()` in `B` therefore means `C`.
- [ ] `BA`
- [ ] `BACA`
- [ ] `CBA`

@@chapter NumPy and pandas

@@mcq Array arithmetic
What does this print?

```
import numpy as np
print(np.array([1, 2, 3]) * 2)
```
@@meta
level: 1
skill: NumPy and pandas
@@output
@@options
- [x] `[2 4 6]` :: Arrays calculate element by element.
- [ ] `[1 2 3 1 2 3]` :: That is what a list does.
- [ ] `[1 2 3 2]`
- [ ] `12`

@@mcq Pick a column
`df` is a DataFrame. What does `df[["price"]]` give you?
@@meta
level: 2
skill: NumPy and pandas
@@options
- [x] A DataFrame with one column :: Double brackets always give a DataFrame.
- [ ] A Series :: Single brackets give a Series.
- [ ] A list of prices
- [ ] A single number

@@mcq Label or position
`df` has the row labels `"a"`, `"b"` and `"c"`. Which line selects the first **two** rows?
@@meta
level: 3
skill: NumPy and pandas
@@options
- [x] `df.loc["a":"b"]` :: Label slices include both ends.
- [ ] `df.iloc[0:1]` :: Position slices leave out the end, so this gives one row.
- [ ] `df.loc[0:2]` :: The rows have text labels, so `loc` cannot use positions.
- [ ] `df["a", "b"]`

@@code Filter an array
@@do
- Write `above_average(values)`. It takes a NumPy array and returns an array with only the values greater than its mean.
@@start
import numpy as np

def above_average(values):
    ____

print(above_average(np.array([1, 2, 3, 10])))
@@solution
import numpy as np

def above_average(values):
    return values[values > values.mean()]

print(above_average(np.array([1, 2, 3, 10])))
@@check
import numpy as np
f = var("above_average")
assert same(f(np.array([1, 2, 3, 10])), np.array([10]))
assert same(f(np.array([1, 5, 6])), np.array([5, 6]))
@@meta
level: 3
skill: NumPy and pandas

@@mcq Two conditions
Which line selects the rows where `price` is below 5 **and** `rating` is above 4?
@@meta
level: 4
skill: NumPy and pandas
@@options
- [x] `df[(df["price"] < 5) & (df["rating"] > 4)]` :: Use `&`, with parentheses around each comparison.
- [ ] `df[df["price"] < 5 and df["rating"] > 4]` :: `and` needs a single True or False, so this raises a ValueError.
- [ ] `df[df["price"] < 5 & df["rating"] > 4]` :: `&` binds tighter than `<`, so the parentheses are needed.
- [ ] `df["price" < 5 & "rating" > 4]`

@@mcq Axis
What does this print?

```
import numpy as np
a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(a.sum(axis=0), a[:, -1])
```
@@meta
level: 5
skill: NumPy and pandas
@@output
@@options
- [x] `[5 7 9] [3 6]` :: `axis=0` adds down the rows, giving one total per column. `[:, -1]` is the last column.
- [ ] `[ 6 15] [3 6]` :: That is `axis=1`.
- [ ] `[5 7 9] [4 5 6]`
- [ ] `21 [3 6]`
