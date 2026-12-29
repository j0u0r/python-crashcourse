title: Introduction to Object-Oriented Programming in Python
blurb: Build your first classes, share behaviour through inheritance and make objects feel like Python.
level: Intermediate
snake: Ball python
colors: #7a4a24 #e3b968 #2a1c12

@@chapter OOP fundamentals | Classes, attributes, methods and constructors.

@@read What is object-oriented programming?
In **procedural** code, data sits in variables and functions work on it. As a program grows, it gets hard to see which function belongs to which data.

**Object-oriented programming** bundles the two. An **object** holds its own data (**attributes**) and knows what it can do (**methods**). A **class** is the blueprint; every object made from it is an **instance**.

You have used objects all along. A string is an instance of the class `str`:

```
type("hi")       # <class 'str'>
"hi".upper()     # a method
```

An attribute has no parentheses. A method does, because it runs code.
@@start
numbers = [3, 1, 2]

print(type(numbers))
numbers.sort()        # a method: it does something
print(numbers)

# dir() lists everything an object has
print([name for name in dir(numbers) if not name.startswith("_")])

@@mcq Get the words right
A game has a class `Player`. The code runs `p = Player()` and then `p.jump()`. Which statement is correct?
@@options
- [x] `p` is an instance of `Player`, and `jump` is a method. :: Right. The class is the blueprint and `p` is one object made from it.
- [ ] `p` is a class, and `jump` is an attribute. :: The class is `Player`. `p` is one object made from it.
- [ ] `Player` is an instance of `p`. :: It is the other way round.
- [ ] `p` is a method of `Player`. :: `p` is an object. The method is `jump`.

@@code Your first class
A class starts with `class` and a name in **CapWords** style. Methods are functions indented inside it, and their first parameter is always `self`: the object the method was called on.

```
class Door:
    def knock(self):
        print("Knock knock")
```
@@do
- Define a class `Robot` with a method `greet` that prints `Beep. Hello.`
- Create an instance called `bot`.
- Call its `greet` method.
@@start
# Define the class


# Create an instance and call greet

@@solution
# Define the class
class Robot:
    def greet(self):
        print("Beep. Hello.")

# Create an instance and call greet
bot = Robot()
bot.greet()
@@check
var("Robot")
assert isinstance(var("bot"), ns["Robot"]), "`bot` should be an instance: `bot = Robot()`."
assert shows(ns["bot"].greet).strip() == "Beep. Hello.", "`greet` should print `Beep. Hello.`"
printed("Beep. Hello.", "Call `bot.greet()`.")
@@hint
You write `self` in the definition but leave it out when you call: `bot.greet()`.

@@code Give the object data
Assign to `self.something` inside a method, and the object remembers it.
@@do
- Write a method `set_name` that takes `name` and stores it in `self.name`.
- Change `greet` so that it prints `Beep. I am` followed by the name.
- Name `bot` `"Pixel"`, then call `greet`.
@@start
class Robot:
    # Write set_name


    def greet(self):
        print("Beep. Hello.")

bot = Robot()

@@solution
class Robot:
    # Write set_name
    def set_name(self, name):
        self.name = name

    def greet(self):
        print("Beep. I am", self.name)

bot = Robot()
bot.set_name("Pixel")
bot.greet()
@@check
r = var("Robot")()
attr(r, "set_name")("Zed")
attr(r, "name", "Zed")
assert shows(r.greet).strip() == "Beep. I am Zed", "`greet` should print `Beep. I am` and then `self.name`."
attr(var("bot"), "name", "Pixel")
printed("Beep. I am Pixel")
@@hint
Inside `greet`, read the name with `self.name`, not `name`.

@@code Methods that change state
Methods can read attributes, change them and return results.
@@do
- Write `charge(self, amount)`, which adds `amount` to `self.battery`.
- Write `minutes_left(self)`, which returns `self.battery * 3`.
- Charge `bot` by `25` and print its minutes left.
@@start
class Robot:
    def set_battery(self, battery):
        self.battery = battery

    # Write charge and minutes_left


bot = Robot()
bot.set_battery(40)

@@solution
class Robot:
    def set_battery(self, battery):
        self.battery = battery

    # Write charge and minutes_left
    def charge(self, amount):
        self.battery = self.battery + amount

    def minutes_left(self):
        return self.battery * 3

bot = Robot()
bot.set_battery(40)
bot.charge(25)
print(bot.minutes_left())
@@check
r = var("Robot")()
r.set_battery(10); attr(r, "charge")(5)
attr(r, "battery", 15)
assert attr(r, "minutes_left")() == 45, "`minutes_left` should return `self.battery * 3`."
attr(var("bot"), "battery", 65)
printed("195")
@@hint
`minutes_left` needs `return`. Without it the method gives back `None`.

@@read The constructor
Setting attributes one method at a time is easy to forget. Python calls a special method, `__init__`, automatically whenever an object is created. That makes it the right place to set every attribute.

```
class Robot:
    def __init__(self, name, battery=100):
        self.name = name
        self.battery = battery

bot = Robot("Pixel")       # battery is 100
```

The arguments you pass to the class go straight to `__init__`. Defining all attributes there means every object starts complete, and a reader can see them all in one place.
@@start
class Robot:
    def __init__(self, name, battery=100):
        self.name = name
        self.battery = battery
        print("Built", name)

a = Robot("Pixel")
b = Robot("Bolt", battery=20)
print(a.battery, b.battery)

@@code Add a constructor
@@do
- Give `Plant` an `__init__` that takes `species` and `height`, with `height` defaulting to `0`.
- Store both as attributes.
- If `height` is negative, store `0` instead and print `Height cannot be negative`.
@@start
class Plant:
    ____

fern = Plant("fern", 12)
seed = Plant("oak")
odd = Plant("ivy", -5)
print(fern.height, seed.height, odd.height)
@@solution
class Plant:
    def __init__(self, species, height=0):
        self.species = species
        if height < 0:
            print("Height cannot be negative")
            height = 0
        self.height = height

fern = Plant("fern", 12)
seed = Plant("oak")
odd = Plant("ivy", -5)
print(fern.height, seed.height, odd.height)
@@check
p = var("Plant")("moss", 3)
attr(p, "species", "moss"); attr(p, "height", 3)
attr(ns["seed"], "height", 0)
attr(ns["odd"], "height", 0)
assert output.count("Height cannot be negative") == 1, "Print `Height cannot be negative` for the ivy only."
@@hint
Defaults go in the parameter list: `def __init__(self, species, height=0):`.

@@code Build a class from scratch
@@do
- Write a class `Point` with a constructor that takes `x` and `y`, both defaulting to `0.0`.
- Add `distance_to_origin()`, which returns the square root of `x² + y²`.
- Add `reflect(axis)`. With `"x"` it changes the sign of `y`; with `"y"` it changes the sign of `x`. For anything else, print an error message.
@@start
import math

# Write the class


pt = Point(3.0, 4.0)
print(pt.distance_to_origin())
pt.reflect("x")
print(pt.x, pt.y)
@@solution
import math

# Write the class
class Point:
    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    def distance_to_origin(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def reflect(self, axis):
        if axis == "x":
            self.y = -self.y
        elif axis == "y":
            self.x = -self.x
        else:
            print("axis must be 'x' or 'y'")

pt = Point(3.0, 4.0)
print(pt.distance_to_origin())
pt.reflect("x")
print(pt.x, pt.y)
@@check
P = var("Point")
d = P()
attr(d, "x", 0.0); attr(d, "y", 0.0)
q = P(6, 8)
assert same(q.distance_to_origin(), 10.0), "`Point(6, 8).distance_to_origin()` should return `10.0`."
q.reflect("x"); assert (q.x, q.y) == (6, -8), "Reflecting `(6, 8)` over `\"x\"` should give `(6, -8)`."
q.reflect("y"); assert (q.x, q.y) == (-6, -8), "Reflecting over `\"y\"` should change the sign of `x`."
assert shows(lambda: q.reflect("z")).strip(), "Print a message when the axis is not `\"x\"` or `\"y\"`."
assert (q.x, q.y) == (-6, -8), "An unknown axis should leave the point unchanged."
@@hint
`math.sqrt()` gives the square root. `reflect` changes the attributes and returns nothing.

@@chapter Inheritance and polymorphism | Share data across a class, then build new classes from old ones.

@@read Class attributes and class methods
An attribute set in `__init__` belongs to one object. An attribute set directly in the class body is **shared** by all instances. Use it for constants.

```
class Robot:
    MAX_SPEED = 12          # shared

    def __init__(self, name):
        self.name = name    # one per robot
```

Read it as `Robot.MAX_SPEED` or `self.MAX_SPEED`.

A **class method** works on the class rather than on one object. Mark it with `@classmethod` and take `cls` as the first parameter. Its main use is a second way to build objects.

```
    @classmethod
    def from_text(cls, text):
        return cls(text.strip())
```
@@start
class Robot:
    MAX_SPEED = 12

    def __init__(self, name):
        self.name = name

    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

a = Robot("Pixel")
b = Robot.from_text("  Bolt ")
print(a.MAX_SPEED, b.MAX_SPEED, Robot.MAX_SPEED)
print(b.name)

@@code Respect the limit
@@do
- Give `Tank` a class attribute `CAPACITY` set to `50`.
- In `fill(litres)`, add `litres` to `self.level`.
- If that would go above `CAPACITY`, set the level to `CAPACITY` instead.
@@start
class Tank:
    ____

    def __init__(self):
        self.level = 0

    def fill(self, litres):
        ____

tank = Tank()
tank.fill(30)
print(tank.level)
tank.fill(30)
print(tank.level)
@@solution
class Tank:
    CAPACITY = 50

    def __init__(self):
        self.level = 0

    def fill(self, litres):
        if self.level + litres > Tank.CAPACITY:
            self.level = Tank.CAPACITY
        else:
            self.level = self.level + litres

tank = Tank()
tank.fill(30)
print(tank.level)
tank.fill(30)
print(tank.level)
@@check
T = var("Tank")
attr(T, "CAPACITY", 50)
t = T(); t.fill(20); attr(t, "level", 20)
t.fill(30); attr(t, "level", 50)
t.fill(1); attr(t, "level", 50)
uses(r"\.CAPACITY", "Refer to `CAPACITY` in `fill` instead of writing 50 again.")
@@hint
Inside a method you need `Tank.CAPACITY` or `self.CAPACITY`. The bare name will not be found.

@@mcq Change a class attribute
What does this print?

```
class Tank:
    capacity = 50

a = Tank()
b = Tank()
a.capacity = 80
print(a.capacity, b.capacity, Tank.capacity)
```
@@output
@@options
- [x] `80 50 50` :: Right. Assigning through `a` creates a new attribute on `a` alone, which hides the shared one.
- [ ] `80 80 80` :: To change it for everyone, assign to the class: `Tank.capacity = 80`.
- [ ] `50 50 50` :: `a` does get its own value of 80.
- [ ] `80 50 80` :: The class itself is not touched by an assignment to `a`.

@@code An alternative constructor
Dates often arrive as text. A class method can turn text into a finished object.
@@do
- Add a class method `from_str` that takes text such as `"2026-04-30"`.
- Split it on `"-"`, convert the parts to integers and return a new object through `cls`.
- Create `launch` from `"2026-04-30"`.
@@start
class Day:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    # Add from_str


launch = ____
print(launch.year, launch.month, launch.day)
@@solution
class Day:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    # Add from_str
    @classmethod
    def from_str(cls, text):
        year, month, day = text.split("-")
        return cls(int(year), int(month), int(day))

launch = Day.from_str("2026-04-30")
print(launch.year, launch.month, launch.day)
@@check
D = var("Day")
d = attr(D, "from_str")("1999-01-02")
assert isinstance(d, D), "`from_str` should return a `Day`."
assert (d.year, d.month, d.day) == (1999, 1, 2), "The year, month and day should be integers taken from the text."
uses(r"@classmethod", "Mark the method with `@classmethod`.")
assert isinstance(D.__dict__["from_str"], classmethod), "Put `@classmethod` directly above `from_str`."
printed("2026 4 30")
@@hint
`"2026-04-30".split("-")` gives `['2026', '04', '30']`. Finish with `return cls(...)`.

@@read Inheritance
Often a new class is a special kind of one you already have. A savings account **is** an account, with something extra. Put the parent in parentheses and the child gets everything it has.

```
class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        self.balance -= amount

class Savings(Account):
    def __init__(self, balance, rate):
        super().__init__(balance)   # let the parent do its part
        self.rate = rate
```

`super()` reaches the parent's version of a method. If the child defines a method with the same name, its own version wins. That is called **overriding**.
@@start
class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        self.balance -= amount

class Savings(Account):
    def __init__(self, balance, rate):
        super().__init__(balance)
        self.rate = rate

s = Savings(100, 0.03)
s.withdraw(20)
print(s.balance, s.rate)
print(isinstance(s, Savings), isinstance(s, Account))

@@code Create a subclass
@@do
- Create `Manager`, a subclass of `Employee`.
- Give it a constructor that takes `name`, `salary` and `team`, a list that defaults to `None`.
- Call the parent constructor with `super()`.
- Store `team` in `self.team`, using an empty list when it is `None`.
- Add `hire(person)`, which appends to `self.team`.
@@start
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def give_raise(self, amount):
        self.salary += amount

# Create Manager


boss = Manager("Rosa", 5000)
boss.hire("Tom")
boss.give_raise(300)
print(boss.name, boss.salary, boss.team)
@@solution
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def give_raise(self, amount):
        self.salary += amount

# Create Manager
class Manager(Employee):
    def __init__(self, name, salary, team=None):
        super().__init__(name, salary)
        if team is None:
            team = []
        self.team = team

    def hire(self, person):
        self.team.append(person)

boss = Manager("Rosa", 5000)
boss.hire("Tom")
boss.give_raise(300)
print(boss.name, boss.salary, boss.team)
@@check
M, E = var("Manager"), var("Employee")
assert issubclass(M, E), "`Manager` should inherit from `Employee`."
uses(r"(super\(\)|Employee)\.__init__\(", "Call the parent constructor with `super().__init__(name, salary)`.")
a, b = M("A", 1), M("B", 2)
a.hire("x")
attr(a, "team", ["x"])
assert b.team == [], "Two managers share one team list. Create a new empty list inside `__init__`, not in the parameter list."
attr(M("C", 3, ["y"]), "team", ["y"])
printed("Rosa 5300 ['Tom']")
@@hint
Start with `class Manager(Employee):`. A default of `team=[]` would be shared by every manager, which is why the default is `None`.

@@code Extend a method
A child's method can add to the parent's version instead of replacing it.
@@do
- In `Manager`, define `give_raise` with the parameters `amount` and `bonus`, with `bonus` defaulting to `1.1`.
- Multiply the two and pass the result to the parent's `give_raise`.
@@start
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def give_raise(self, amount):
        self.salary += amount

class Manager(Employee):
    ____

boss = Manager("Rosa", 5000)
boss.give_raise(1000)
print(boss.salary)
boss.give_raise(1000, bonus=1.5)
print(boss.salary)
@@solution
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def give_raise(self, amount):
        self.salary += amount

class Manager(Employee):
    def give_raise(self, amount, bonus=1.1):
        super().give_raise(amount * bonus)

boss = Manager("Rosa", 5000)
boss.give_raise(1000)
print(boss.salary)
boss.give_raise(1000, bonus=1.5)
print(boss.salary)
@@check
m = var("Manager")("A", 100)
m.give_raise(10); attr(m, "salary", 111.0)
m.give_raise(10, 2); attr(m, "salary", 131.0)
uses(r"(super\(\)|Employee)\.give_raise\(", "Call the parent's `give_raise` instead of repeating its code.")
@@hint
`super().give_raise(amount * bonus)` is the whole body.

@@mcq Inherited class attributes
What does this print?

```
class Vehicle:
    wheels = 4

class Bike(Vehicle):
    wheels = 2

class Van(Vehicle):
    pass

Vehicle.wheels = 6
print(Bike.wheels, Van.wheels)
```
@@output
@@options
- [x] `2 6` :: Right. `Bike` has its own value. `Van` has none, so it looks up to `Vehicle` and sees the change.
- [ ] `6 6` :: `Bike` defines its own `wheels`, which hides the parent's.
- [ ] `2 4` :: `Van` keeps no copy. It looks the value up in `Vehicle` each time.
- [ ] `AttributeError` :: `Van` inherits `wheels` from `Vehicle`.

@@chapter Integrating with standard Python | Teach your objects to compare, print and raise errors.

@@read Special methods
By default two objects with the same data are **not** equal, because Python compares where they live in memory. Printing one shows something like `<__main__.Song object at 0x7f...>`.

Special methods, with double underscores, change that:

- `__eq__(self, other)` runs for `==`
- `__lt__`, `__gt__` run for `<`, `>`
- `__str__(self)` runs for `print()` and `str()`: meant for people
- `__repr__(self)` runs in the shell and for `repr()`: meant for developers, ideally code that would recreate the object

`__str__` and `__repr__` must **return** a string, not print it. If there is no `__str__`, Python uses `__repr__`.
@@start
class Song:
    def __init__(self, title):
        self.title = title

    def __eq__(self, other):
        return self.title == other.title

    def __repr__(self):
        return f"Song('{self.title}')"

print(Song("Drift") == Song("Drift"))
print(Song("Drift"))
print([Song("Drift"), Song("Tide")])

@@code Define equality
Two bank accounts are the same if they have the same number. But a phone with that number is not an account, so check the type as well.
@@do
- Write `__eq__` for `Account`. It returns `True` when both `number` **and** the type match.
@@start
class Phone:
    def __init__(self, number):
        self.number = number

class Account:
    def __init__(self, number, balance=0):
        self.number = number
        self.balance = balance

    # Write __eq__


print(Account(123, 50) == Account(123, 900))
print(Account(123) == Account(456))
print(Account(123) == Phone(123))
@@solution
class Phone:
    def __init__(self, number):
        self.number = number

class Account:
    def __init__(self, number, balance=0):
        self.number = number
        self.balance = balance

    # Write __eq__
    def __eq__(self, other):
        return type(self) == type(other) and self.number == other.number

print(Account(123, 50) == Account(123, 900))
print(Account(123) == Account(456))
print(Account(123) == Phone(123))
@@check
A = var("Account")
assert (A(1, 5) == A(1, 9)) is True, "Accounts with the same number should be equal, whatever the balance."
assert (A(1) == A(2)) is False, "Accounts with different numbers should not be equal."
assert (A(1) == ns["Phone"](1)) is False, "An account should not equal a phone. Compare the types too."
assert (A(1) == "text") is False, "Comparing with a string should give `False`, not an error. Check the type first."
@@hint
Check the type first. `and` stops at the first `False`, so `other.number` is never read on something without a number.

@@code Readable objects
@@do
- Write `__str__` so that `print(trip)` shows `Oslo, 4 nights`.
- Write `__repr__` so that `repr(trip)` gives `Trip('Oslo', 4)`.
@@start
class Trip:
    def __init__(self, city, nights):
        self.city = city
        self.nights = nights

    # Write __str__ and __repr__


trip = Trip("Oslo", 4)
print(trip)
print(repr(trip))
@@solution
class Trip:
    def __init__(self, city, nights):
        self.city = city
        self.nights = nights

    # Write __str__ and __repr__
    def __str__(self):
        return f"{self.city}, {self.nights} nights"

    def __repr__(self):
        return f"Trip('{self.city}', {self.nights})"

trip = Trip("Oslo", 4)
print(trip)
print(repr(trip))
@@check
t = var("Trip")("Rome", 2)
assert str(t) == "Rome, 2 nights", f"`str(Trip('Rome', 2))` should give `Rome, 2 nights`, but gave `{str(t)}`."
assert repr(t) == "Trip('Rome', 2)", f"`repr(Trip('Rome', 2))` should give `Trip('Rome', 2)`, but gave `{repr(t)}`."
@@hint
Mind the quotes around the city in `__repr__`: `f"Trip('{self.city}', {self.nights})"`.

@@read Exceptions
An unhandled error stops the program. `try` and `except` let you respond instead.

```
try:
    value = int(text)
except ValueError:
    value = 0
finally:
    print("This always runs")
```

Raise your own with `raise`. Exceptions are classes, so you can create a specific kind by inheriting from `Exception`. The body can be empty.

```
class LowFuelError(Exception):
    pass

raise LowFuelError("Only 2 litres left")
```
@@start
class LowFuelError(Exception):
    pass

def drive(litres):
    if litres < 5:
        raise LowFuelError(f"Only {litres} litres left")
    print("Driving")

try:
    drive(9)
    drive(2)
except LowFuelError as error:
    print("Stopped:", error)
finally:
    print("Trip over")

@@code Catch exceptions
@@do
- Write `invert_at(numbers, index)`, which returns `1 / numbers[index]`.
- If the index does not exist, print `No such index` and return `None`.
- If the number is zero, print `Cannot divide by zero` and return `None`.
@@start
def invert_at(numbers, index):
    ____

data = [4, 0, 5]
print(invert_at(data, 0))
print(invert_at(data, 1))
print(invert_at(data, 9))
@@solution
def invert_at(numbers, index):
    try:
        return 1 / numbers[index]
    except IndexError:
        print("No such index")
    except ZeroDivisionError:
        print("Cannot divide by zero")

data = [4, 0, 5]
print(invert_at(data, 0))
print(invert_at(data, 1))
print(invert_at(data, 9))
@@check
returns("invert_at", [[2], 0], 0.5)
uses("Try", "Use `try` and `except`.")
f = ns["invert_at"]
assert shows(lambda: f([0], 0)).strip() == "Cannot divide by zero", "Print `Cannot divide by zero` when the number is 0."
assert shows(lambda: f([1], 7)).strip() == "No such index", "Print `No such index` when the index is too large."
returns("invert_at", [[0], 0], None)
@@hint
You need two `except` blocks: `IndexError` and `ZeroDivisionError`.

@@code Raise your own exception
@@do
- Create an exception class `BalanceError` that inherits from `Exception`.
- In `Account.__init__`, raise it with the message `Balance cannot be negative` when `balance` is below 0. Otherwise set the attributes.
@@start
# Create BalanceError


class Account:
    def __init__(self, owner, balance):
        ____

print(Account("Mina", 20).balance)

try:
    Account("Otto", -5)
except BalanceError as error:
    print("Refused:", error)
@@solution
# Create BalanceError
class BalanceError(Exception):
    pass

class Account:
    def __init__(self, owner, balance):
        if balance < 0:
            raise BalanceError("Balance cannot be negative")
        self.owner = owner
        self.balance = balance

print(Account("Mina", 20).balance)

try:
    Account("Otto", -5)
except BalanceError as error:
    print("Refused:", error)
@@check
B, A = var("BalanceError"), var("Account")
assert issubclass(B, Exception), "`BalanceError` should inherit from `Exception`."
attr(A("x", 0), "balance", 0)
attr(A("x", 0), "owner", "x")
raises(lambda: A("x", -1), B, "A negative balance should raise `BalanceError`.")
printed("Refused: Balance cannot be negative")
@@hint
`raise` ends the constructor at once, so no `else` is needed.
