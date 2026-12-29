title: Object-Oriented Programming in Python
blurb: Go further: customise existing classes, design safe hierarchies and control access to data.
level: Advanced
snake: Gaboon viper
colors: #6b4c8a #d9b8a6 #2d2140

@@chapter OOP fundamentals | A faster pass over classes, with more demanding tasks.

@@read Think in objects
Good classes start with a question: what does this thing **know**, and what can it **do**? The answers are its state and its behaviour. Together they make its **interface**, the part other code relies on.

Keeping state and behaviour together, and hiding the details behind the interface, is called **encapsulation**. The rest of the program can use the object without knowing how it works inside.

When you meet an unfamiliar object, explore it:

```
type(obj)      # its class
dir(obj)       # its attributes and methods
help(obj)      # its documentation
vars(obj)      # its own data, as a dictionary
```
@@start
class Playlist:
    """An ordered collection of song titles."""

    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, title):
        self.songs.append(title)

mix = Playlist("Focus")
mix.add("Drift")

print(type(mix))
print(vars(mix))
help(Playlist)

@@code Explore an unknown object
`mystery` is an object somebody else made. Find out what it can do and use it. The shell under the editor is handy here: try `dir(mystery)` and `help(mystery)`.
@@setup
class _Vault:
    """A small vault. Read the clue, then call open() with the code."""

    def __init__(self):
        self.clue = "The code is the number of letters in 'encapsulation', times 100."

    def open(self, code):
        """Return the secret if the code is right, otherwise None."""
        return "objects all the way down" if code == 1300 else None

_Vault.__name__ = "Vault"
mystery = _Vault()
del _Vault
@@do
- Print the attribute of `mystery` that holds text.
- Call the right method with the right argument, and store the result in `secret`.
@@start
print(help(mystery))

secret = ____
@@solution
print(mystery.clue)

secret = mystery.open(1300)
@@check
printed("times 100", "Print the attribute that holds the clue.")
var("secret", "objects all the way down", "That is not the secret. `open()` returns `None` when the code is wrong.")
@@hint
The attribute is called `clue`. 'encapsulation' has 13 letters.

@@code A class that keeps a record
@@do
- Write a class `Thermostat` whose constructor takes `target`, with a default of `21`. It also creates an empty list `history`.
- Add `read(temperature)`, which appends the temperature to `history` and returns `"heat"` if it is below `target`, or `"off"` otherwise.
- Add `average()`, which returns the mean of `history`, or `None` when there are no readings yet.
@@start
class Thermostat:
    ____

room = Thermostat(20)
print(room.average())
print(room.read(18.5))
print(room.read(20.5))
print(room.average())
@@solution
class Thermostat:
    def __init__(self, target=21):
        self.target = target
        self.history = []

    def read(self, temperature):
        self.history.append(temperature)
        if temperature < self.target:
            return "heat"
        return "off"

    def average(self):
        if not self.history:
            return None
        return sum(self.history) / len(self.history)

room = Thermostat(20)
print(room.average())
print(room.read(18.5))
print(room.read(20.5))
print(room.average())
@@check
T = var("Thermostat")
t, other = T(), T(10)
attr(t, "target", 21); attr(t, "history", [])
assert t.average() is None, "`average()` should return `None` before the first reading."
assert t.read(20) == "heat", "A reading below the target should return `\"heat\"`."
assert t.read(21) == "off", "A reading equal to the target should return `\"off\"`."
attr(t, "history", [20, 21])
assert same(t.average(), 20.5), "`average()` should return the mean of `history`."
assert other.history == [], "Every thermostat needs its own list. Create it inside `__init__`."
@@hint
An empty list counts as `False`, so `if not self.history:` catches the first case.

@@mcq Spot the bug
Every new `Cart` seems to contain things from other carts. Why?

```
class Cart:
    def __init__(self, items=[]):
        self.items = items

    def add(self, item):
        self.items.append(item)
```
@@options
- [x] The default list is created once and shared by every cart. :: Right. Default values are made when the function is defined. Use `items=None` and create the list inside.
- [ ] `items` should be `self.items` in the parameter list. :: That is not valid Python. Parameters are plain names.
- [ ] `append` returns a new list that is never stored. :: `append` changes the list in place, which is what we want here.
- [ ] `add` needs a `return` statement. :: It changes the object, so it has nothing to return.

@@chapter Inheritance and polymorphism | Share data between instances and customise classes you did not write.

@@read Building on other people's classes
Inheritance works with any class, including ones from Python itself or a package. Inherit from `list` or `pd.DataFrame` and you get all of their behaviour for free, ready to extend.

```
class LoudList(list):
    def append(self, item):
        print("Adding", item)
        super().append(item)
```

Two rules keep this safe:

- Accept whatever the parent accepts. `*args` and `**kwargs` pass on any arguments without listing them.
- Call the parent's method for the original work, rather than copying it.
@@start
class LoudList(list):
    def append(self, item):
        print("Adding", item)
        super().append(item)

names = LoudList(["Ana"])
names.append("Ben")

print(names, len(names))
print(isinstance(names, list))

@@code Count the instances
Class attributes can track something about the whole class, such as handing out unique numbers.
@@do
- Give `Ticket` a class attribute `issued` that starts at `0`.
- In the constructor, add 1 to `Ticket.issued`, then store the new value in `self.number`.
- Add a class method `reset` that sets `issued` back to `0`.
@@start
class Ticket:
    ____

a = Ticket()
b = Ticket()
print(a.number, b.number, Ticket.issued)
Ticket.reset()
print(Ticket().number)
@@solution
class Ticket:
    issued = 0

    def __init__(self):
        Ticket.issued += 1
        self.number = Ticket.issued

    @classmethod
    def reset(cls):
        cls.issued = 0

a = Ticket()
b = Ticket()
print(a.number, b.number, Ticket.issued)
Ticket.reset()
print(Ticket().number)
@@check
T = var("Ticket")
assert isinstance(T.__dict__.get("reset"), classmethod), "Mark `reset` with `@classmethod`."
T.reset()
attr(T, "issued", 0)
x, y = T(), T()
assert (x.number, y.number) == (1, 2), "After a reset, the next two tickets should have the numbers 1 and 2."
attr(T, "issued", 2)
printed("1 2 2 1")
@@hint
`self.issued += 1` would create an attribute on the object. Use `Ticket.issued += 1`.

@@code Two ways to build
@@do
- Add a class method `from_hex` to `Colour`. It takes text such as `"#ff8000"`.
- Convert each pair of digits with `int(pair, 16)` and return a `Colour`.
- Make sure it also works on subclasses: `Paint.from_hex(...)` must return a `Paint`.
@@start
class Colour:
    def __init__(self, red, green, blue):
        self.red, self.green, self.blue = red, green, blue

    # Add from_hex


class Paint(Colour):
    pass

orange = Colour.from_hex("#ff8000")
print(orange.red, orange.green, orange.blue)
print(type(Paint.from_hex("#000000")).__name__)
@@solution
class Colour:
    def __init__(self, red, green, blue):
        self.red, self.green, self.blue = red, green, blue

    # Add from_hex
    @classmethod
    def from_hex(cls, text):
        return cls(int(text[1:3], 16), int(text[3:5], 16), int(text[5:7], 16))

class Paint(Colour):
    pass

orange = Colour.from_hex("#ff8000")
print(orange.red, orange.green, orange.blue)
print(type(Paint.from_hex("#000000")).__name__)
@@check
C, P = var("Colour"), var("Paint")
c = attr(C, "from_hex")("#0a10ff")
assert (c.red, c.green, c.blue) == (10, 16, 255), "`Colour.from_hex(\"#0a10ff\")` should give 10, 16 and 255."
assert type(P.from_hex("#000000")) is P, "Return `cls(...)` instead of `Colour(...)`, so subclasses build themselves."
@@hint
Skip the `#`: the pairs are `text[1:3]`, `text[3:5]` and `text[5:7]`.

@@mcq Which method runs?
What does this print?

```
class A:
    def name(self):
        return "A"
    def hello(self):
        return "I am " + self.name()

class B(A):
    def name(self):
        return "B"

print(B().hello())
```
@@output
@@options
- [x] `I am B` :: Right. `self` is a `B`, so `self.name()` finds B's version first, even though `hello` was written in `A`.
- [ ] `I am A` :: `hello` lives in `A`, but `self` is still a `B` object.
- [ ] `AttributeError` :: `B` inherits `hello` from `A`.
- [ ] `None` :: Both methods return a string.

@@code Customise a DataFrame
Extend pandas with a table that remembers when it was made, and writes that to its CSV files.
@@do
- Create `StampedFrame`, a subclass of `pd.DataFrame`.
- Its constructor takes `*args` and `**kwargs`, passes them to `pd.DataFrame.__init__()`, and stores `datetime.today()` in `self.created_at`.
- Override `to_csv(*args, **kwargs)`: copy the table with `self.copy()`, add a column `created_at` to the copy, and return `pd.DataFrame.to_csv()` called on the copy with the same arguments.
@@start
import warnings
import pandas as pd
from datetime import datetime
warnings.filterwarnings("ignore")  # pandas warns about new attributes

class StampedFrame(pd.DataFrame):
    ____

table = StampedFrame({"cups": [340, 620]})
print(table)
print(table.to_csv())
@@solution
import warnings
import pandas as pd
from datetime import datetime
warnings.filterwarnings("ignore")  # pandas warns about new attributes

class StampedFrame(pd.DataFrame):
    def __init__(self, *args, **kwargs):
        pd.DataFrame.__init__(self, *args, **kwargs)
        self.created_at = datetime.today()

    def to_csv(self, *args, **kwargs):
        copy = self.copy()
        copy["created_at"] = self.created_at
        return pd.DataFrame.to_csv(copy, *args, **kwargs)

table = StampedFrame({"cups": [340, 620]})
print(table)
print(table.to_csv())
@@check
import pandas as pd
from datetime import datetime
S = var("StampedFrame")
assert issubclass(S, pd.DataFrame), "`StampedFrame` should inherit from `pd.DataFrame`."
s = S({"a": [1]}, index=["r"])
assert isinstance(attr(s, "created_at"), datetime), "Store `datetime.today()` in `self.created_at`."
text = s.to_csv(index=False)
assert text, "`to_csv` should return what `pd.DataFrame.to_csv()` returns."
assert text.split("\n")[0].strip() == "a,created_at", "The CSV should have the original columns plus `created_at`, and pass on arguments such as `index=False`."
assert list(s.columns) == ["a"], "Add the column to a copy, not to the table itself."
@@hint
Inside the methods, call the parent directly: `pd.DataFrame.__init__(self, *args, **kwargs)`.

@@chapter Integrating with standard Python | Comparison, formatting and exception hierarchies.

@@read Objects that behave like built-ins
Python's operators are shortcuts for special methods. `a == b` calls `a.__eq__(b)`, `a < b` calls `a.__lt__(b)`, and `a + b` calls `a.__add__(b)`.

When the two sides have different types, and one class is a **child** of the other, Python tries the **child's** method first.

If your method cannot handle the other type, return `NotImplemented`. Python then tries the other object, and falls back to a sensible default.

Exceptions form a tree as well. `except` catches the class you name **and all its children**, so list the most specific first.

```
except ZeroDivisionError:   # a child of ArithmeticError
except ArithmeticError:
```
@@start
class Money:
    def __init__(self, cents):
        self.cents = cents

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.cents + other.cents)

    def __str__(self):
        return f"${self.cents / 100:.2f}"

print(Money(250) + Money(199))

try:
    Money(250) + 5
except TypeError as error:
    print(error)

@@mcq Whose method runs?
What does this print?

```
class Parent:
    def __eq__(self, other):
        print("Parent")
        return True

class Child(Parent):
    def __eq__(self, other):
        print("Child")
        return True

Parent() == Child()
```
@@output
@@options
- [x] `Child` :: Right. When one side is a child class that overrides the method, Python tries the child first, whichever side it is on.
- [ ] `Parent` :: That would be true for unrelated classes. Here the right side is a child of the left, so it goes first.
- [ ] `Parent Child` :: The first method returned an answer, so the other one never runs.
- [ ] `TypeError` :: Both classes define `__eq__`, so the comparison works.

@@code Sort your own objects
`sorted()` only needs to know what "less than" means. Give it `__lt__` and your objects can be sorted.
@@do
- Write `__eq__` for `Version`, comparing `major` and `minor`.
- Write `__lt__`, so that 1.9 comes before 1.10, and 1.10 before 2.0.
- In both, return `NotImplemented` when `other` is not a `Version`.
- Write `__repr__`, which returns text such as `Version(1, 9)`.
@@start
class Version:
    def __init__(self, major, minor):
        self.major = major
        self.minor = minor

    ____

print(sorted([Version(2, 0), Version(1, 10), Version(1, 9)]))
print(Version(1, 0) == "1.0")
@@solution
class Version:
    def __init__(self, major, minor):
        self.major = major
        self.minor = minor

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return (self.major, self.minor) == (other.major, other.minor)

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return (self.major, self.minor) < (other.major, other.minor)

    def __repr__(self):
        return f"Version({self.major}, {self.minor})"

print(sorted([Version(2, 0), Version(1, 10), Version(1, 9)]))
print(Version(1, 0) == "1.0")
@@check
V = var("Version")
assert V(1, 2) == V(1, 2) and not V(1, 2) == V(1, 3), "Versions are equal when both numbers match."
assert V(1, 9) < V(1, 10) and V(1, 10) < V(2, 0), "`Version(1, 9)` should come before `Version(1, 10)`, and that before `Version(2, 0)`."
assert not V(2, 0) < V(1, 5) and not V(1, 1) < V(1, 1), "Compare `major` first, and `minor` only when `major` is the same."
assert repr(V(3, 4)) == "Version(3, 4)", "`repr(Version(3, 4))` should be `Version(3, 4)`."
assert V(1, 0).__eq__("1.0") is NotImplemented and V(1, 0).__lt__(5) is NotImplemented, "Return `NotImplemented` when `other` is not a `Version`."
@@hint
Tuples compare item by item, so `(1, 9) < (1, 10)` does exactly what you need.

@@code Format a report line
f-strings can format numbers: `{price:.2f}` gives two decimals, `{n:,}` adds thousands separators and `{name:<10}` pads to ten characters.
@@do
- Write `__str__` for `Invoice` so that it returns three lines: `Invoice 17`, then `Client: Nori Ltd`, then `Total: $12,450.50`.
- Write `__repr__` so that it returns `Invoice(17, 'Nori Ltd', 12450.5)`. Use `!r` for the client: `{self.client!r}` adds the quotes for you.
@@start
class Invoice:
    def __init__(self, number, client, total):
        self.number = number
        self.client = client
        self.total = total

    ____

bill = Invoice(17, "Nori Ltd", 12450.5)
print(bill)
print([bill])
@@solution
class Invoice:
    def __init__(self, number, client, total):
        self.number = number
        self.client = client
        self.total = total

    def __str__(self):
        return f"Invoice {self.number}\nClient: {self.client}\nTotal: ${self.total:,.2f}"

    def __repr__(self):
        return f"Invoice({self.number}, {self.client!r}, {self.total})"

bill = Invoice(17, "Nori Ltd", 12450.5)
print(bill)
print([bill])
@@check
i = var("Invoice")(3, "O'Neil", 1000)
want = "Invoice 3\nClient: O'Neil\nTotal: $1,000.00"
assert str(i).strip() == want, f"`str()` should give three lines ending in `Total: $1,000.00`, but gave `{str(i)!r}`."
assert repr(i) == "Invoice(3, \"O'Neil\", 1000)", f"`repr()` should give `Invoice(3, \"O'Neil\", 1000)`, but gave `{repr(i)}`."
@@hint
The two format codes combine: `{self.total:,.2f}`. Start a new line with `\n`.

@@code An exception hierarchy
@@do
- Create `PaymentError`, which inherits from `Exception`, and `LimitError`, which inherits from `PaymentError`.
- In `pay`, raise `LimitError("Over the limit")` when `amount` is above `500`. Raise `PaymentError("Invalid amount")` when it is `0` or less. Otherwise return `"paid"`.
- In `attempt`, call `pay` and return its result. Return `"ask the bank"` on a `LimitError` and `"failed"` on any other `PaymentError`.
@@start
# Create the exceptions


def pay(amount):
    ____

def attempt(amount):
    ____

print(attempt(50), attempt(900), attempt(-1))
@@solution
# Create the exceptions
class PaymentError(Exception):
    pass

class LimitError(PaymentError):
    pass

def pay(amount):
    if amount > 500:
        raise LimitError("Over the limit")
    if amount <= 0:
        raise PaymentError("Invalid amount")
    return "paid"

def attempt(amount):
    try:
        return pay(amount)
    except LimitError:
        return "ask the bank"
    except PaymentError:
        return "failed"

print(attempt(50), attempt(900), attempt(-1))
@@check
P, L = var("PaymentError"), var("LimitError")
assert issubclass(L, P) and issubclass(P, Exception), "`LimitError` should inherit from `PaymentError`, and that from `Exception`."
returns("pay", [500], "paid")
raises(lambda: ns["pay"](501), L, "`pay(501)` should raise `LimitError`.")
raises(lambda: ns["pay"](0), P, "`pay(0)` should raise `PaymentError`.")
returns("attempt", [501], "ask the bank")
returns("attempt", [0], "failed")
returns("attempt", [10], "paid")
@@hint
Put `except LimitError` first. The other way round, `PaymentError` would catch both.

@@chapter Best practices of class design | Safe hierarchies, private data and properties.

@@read Polymorphism and substitution
**Polymorphism** means using one interface for different kinds of objects. This function works on anything with a `withdraw` method, and never asks for the type:

```
def close_all(accounts):
    for account in accounts:
        account.withdraw(account.balance)
```

It is only safe if children behave as the parent promised. This is the **Liskov substitution principle**: wherever a parent works, a child must work too, without surprises. In practice a child should:

- accept at least the inputs the parent accepts
- return the same kind of result
- raise no unexpected new errors
- keep the parent's rules about its data

If a subclass cannot do that, inheritance is probably the wrong tool.
@@start
class Dog:
    def speak(self):
        return "Woof"

class Parrot:
    def speak(self):
        return "Hello, dog"

# Same call, different behaviour
for animal in [Dog(), Parrot()]:
    print(animal.speak())

@@code Polymorphic methods
@@do
- Create `Circle` with an attribute `radius`, and `Rectangle` with `width` and `height`.
- Give each a method `area()`. Use `math.pi` for the circle.
- Write `total_area(shapes)`, which adds up the areas without ever checking a type.
@@start
import math

# Write the classes


def total_area(shapes):
    ____

print(total_area([Circle(1), Rectangle(2, 3)]))
@@solution
import math

# Write the classes
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

def total_area(shapes):
    return sum(shape.area() for shape in shapes)

print(total_area([Circle(1), Rectangle(2, 3)]))
@@check
import math as m
C, R = var("Circle"), var("Rectangle")
attr(C(2), "radius", 2); attr(R(2, 5), "width", 2); attr(R(2, 5), "height", 5)
assert same(C(2).area(), 4 * m.pi), "The area of a circle is `math.pi * radius ** 2`."
assert R(2, 5).area() == 10, "The area of a rectangle is `width * height`."
class Odd:
    def area(self): return 100
f = var("total_area")
assert same(f([R(1, 1), Odd()]), 101), "`total_area` should work for any object with an `area()` method."
assert f([]) == 0, "`total_area([])` should return 0."
assert "isinstance" not in code and "type(" not in code, "Do not check types. Just call `area()` on each shape."
@@hint
Loop over `shapes` and add up `shape.area()`.

@@mcq Square and rectangle
In mathematics a square is a rectangle. In this code, what goes wrong when `Square` inherits from `Rectangle`?

```
class Rectangle:
    def __init__(self, w, h):
        self.w, self.h = w, h

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

s = Square(4)
s.w = 7
```
@@options
- [x] `s` is now 7 by 4, so it is no longer a square. :: Right. Code that is fine for any rectangle breaks the rule a square must keep, so `Square` cannot stand in for `Rectangle`.
- [ ] Setting `s.w` raises an `AttributeError`. :: Python lets you set it. That is what makes the problem easy to miss.
- [ ] `s.h` changes to 7 as well. :: Nothing in the code links the two.
- [ ] `super().__init__()` cannot take the same value twice. :: It can. The two parameters just get equal values.

@@read Private attributes and properties
Python does not lock attributes. It relies on naming:

- `name`: public. Use it freely.
- `_name`: internal. Leave it alone outside the class.
- `__name`: Python renames it to `_ClassName__name`, so a subclass cannot overwrite it by accident.

To check values when someone sets them, use a **property**. It looks like an attribute from outside, but runs your code.

```
class Tank:
    def __init__(self, level):
        self.level = level       # goes through the setter

    @property
    def level(self):
        return self._level

    @level.setter
    def level(self, value):
        if value < 0:
            raise ValueError("level cannot be negative")
        self._level = value
```

Leave out the setter and the attribute becomes read-only.
@@start
class Tank:
    def __init__(self, level):
        self.level = level

    @property
    def level(self):
        return self._level

    @level.setter
    def level(self, value):
        if value < 0:
            raise ValueError("level cannot be negative")
        self._level = value

tank = Tank(10)
tank.level = 25          # looks like a plain attribute
print(tank.level)

try:
    tank.level = -3
except ValueError as error:
    print(error)

@@code Internal helpers
A leading underscore tells other developers: this may change, do not rely on it.
@@do
- Give `Day` an internal class attribute `_MAX_MONTH` set to `12`.
- Add an internal method `_is_valid()`, which returns whether `month` is from `1` to `_MAX_MONTH`.
- In the constructor, raise a `ValueError` when `_is_valid()` returns `False`.
@@start
class Day:
    ____

    def __init__(self, month, day):
        self.month = month
        self.day = day
        ____

    ____

print(Day(12, 25)._is_valid())
try:
    Day(13, 1)
except ValueError:
    print("Refused")
@@solution
class Day:
    _MAX_MONTH = 12

    def __init__(self, month, day):
        self.month = month
        self.day = day
        if not self._is_valid():
            raise ValueError("month must be from 1 to 12")

    def _is_valid(self):
        return 1 <= self.month <= Day._MAX_MONTH

print(Day(12, 25)._is_valid())
try:
    Day(13, 1)
except ValueError:
    print("Refused")
@@check
D = var("Day")
attr(D, "_MAX_MONTH", 12)
d = D(1, 1)
assert attr(d, "_is_valid")() is True, "`_is_valid()` should return `True` for month 1."
d.month = 0
assert d._is_valid() is False, "`_is_valid()` should return `False` for month 0."
raises(lambda: D(13, 1), ValueError, "`Day(13, 1)` should raise a `ValueError`.")
uses(r"(self|Day|cls)\._is_valid\(\)", "Call `self._is_valid()` in the constructor.")
printed("True Refused")
@@hint
Set the attributes first, then check: `if not self._is_valid():`.

@@code Create a property
@@do
- Turn `balance` into a property that returns `self._balance`.
- Add a setter that raises a `ValueError` for negative values, and otherwise stores the value in `self._balance`.
- Make the constructor go through the setter as well, so `Customer("Lee", -1)` is refused.
@@start
class Customer:
    def __init__(self, name, balance):
        self.name = name
        ____

    # Property and setter


lee = Customer("Lee", 100)
lee.balance = 250
print(lee.balance)
@@solution
class Customer:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    # Property and setter
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("balance cannot be negative")
        self._balance = value

lee = Customer("Lee", 100)
lee.balance = 250
print(lee.balance)
@@check
C = var("Customer")
assert isinstance(C.__dict__.get("balance"), property), "`balance` should be a property. Use `@property`."
c = C("A", 5)
attr(c, "balance", 5)
c.balance = 9
attr(c, "balance", 9); attr(c, "_balance", 9)
raises(lambda: setattr(c, "balance", -1), ValueError, "Setting a negative balance should raise a `ValueError`.")
raises(lambda: C("B", -1), ValueError, "The constructor should refuse a negative balance too. Assign to `self.balance` there.")
c.balance = 0
@@hint
The getter and the setter have the same name: `balance`. The setter is marked `@balance.setter`.

@@code Read-only and calculated
A property can also calculate its value on demand, so it is never out of date.
@@do
- Make `created` read-only: store it in `_created` and add a property without a setter.
- Add a property `total` that calculates the sum of `prices` each time it is read.
@@start
class Order:
    def __init__(self, created, prices):
        self._created = created
        self.prices = prices

    ____

order = Order("2026-12-29", [5, 7])
order.prices.append(8)
print(order.created, order.total)

try:
    order.created = "1999-01-01"
except AttributeError:
    print("created is read-only")
@@solution
class Order:
    def __init__(self, created, prices):
        self._created = created
        self.prices = prices

    @property
    def created(self):
        return self._created

    @property
    def total(self):
        return sum(self.prices)

order = Order("2026-12-29", [5, 7])
order.prices.append(8)
print(order.created, order.total)

try:
    order.created = "1999-01-01"
except AttributeError:
    print("created is read-only")
@@check
o = var("Order")("today", [1, 2])
attr(o, "created", "today"); attr(o, "total", 3)
o.prices.append(4)
assert o.total == 7, "`total` should be calculated each time it is read."
raises(lambda: setattr(o, "created", "x"), AttributeError, "`created` should be read-only. Leave out the setter.")
raises(lambda: setattr(o, "total", 1), AttributeError, "`total` should be a property without a setter.")
printed("2026-12-29 20 created is read-only")
@@hint
You need two methods marked `@property`, and no setters.
