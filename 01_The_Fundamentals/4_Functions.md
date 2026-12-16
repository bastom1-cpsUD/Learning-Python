# Guide 4: Functions

**Reading:** Think Python, Chapter 3: Functions (all sections)

## What You Will Do

- See why repeating code is a problem
- Learn to **define** and **call** your own functions
- Learn about **parameters**, **arguments**, and **return values**
- Understand **scope**: why variables inside a function are temporary
- **Practice:** build a *function chain* (input, calculate, print)

## The Problem: Repeating Yourself

Say you want to compute the area of a circle, $A = \pi r^2$, for three circles, and you want the user to give you each radius. With what you know so far, you would write:

```python
radius = float(input('Enter a radius: '))
area = 3.14159 * radius ** 2
print(f'A circle with radius {radius} has area {area:.2f}')

radius = float(input('Enter a radius: '))
area = 3.14159 * radius ** 2
print(f'A circle with radius {radius} has area {area:.2f}')

radius = float(input('Enter a radius: '))
area = 3.14159 * radius ** 2
print(f'A circle with radius {radius} has area {area:.2f}')
```

It works, but think about what happens when:

- You notice you made a typo in the formula. You have to fix it in **three** places, and hope you don't miss one.
- You want a more precise value of pi. Three places again.
- You need to do it 100 times instead of 3.

The same three lines, copied over and over. A much better option is to write those lines **once**, give them a name, and then just use the name whenever you need them. That's a **function**.

```python
def circle_area():
    radius = float(input('Enter a radius: '))
    area = 3.14159 * radius ** 2
    print(f'A circle with radius {radius} has area {area:.2f}')

circle_area()
circle_area()
circle_area()
```

Same behavior, the formula lives in exactly one place, and you can read the bottom three lines and know immediately what the program does.

## Defining a Function

```python
def function_name():
    statement
    statement
```

- `def` is the keyword that says "I'm defining a new function."
- The **name** follows the same rules as variable names.
- The parentheses `()` and the colon `:` are required.
- The **body** is every line *indented* underneath. Python uses indentation (4 spaces, by convention) to know which lines belong to the function. The body ends at the first line that is not indented.

Defining a function **does not run it**. It just teaches Python a new word. The body only runs when you **call** the function by writing its name followed by parentheses:

```python
circle_area()
```

A function must be defined *before* it's called, so definitions usually go at the top of a script.

## Parameters and Arguments

Most functions need some information to do their job. You can hand values to a function by putting them inside the parentheses.

```python
def greet(name):
    print(f'Hello, {name}!')

greet('Ada')       # Hello, Ada!
greet('Grace')     # Hello, Grace!
```

- `name` in the definition is a **parameter**, a variable that will hold whatever is passed in.
- `'Ada'` in the call is an **argument**, the actual value being passed in.

When `greet('Ada')` runs, Python does an assignment behind the scenes, `name = 'Ada'`, and then runs the body.

A function can have several parameters, separated by commas. Arguments are matched to parameters **in order**:

```python
def describe(name, age):
    print(f'{name} is {age} years old.')

describe('Ada', 36)
```

## Return Values

`print` shows a value on the screen, but the value is then gone and the rest of your program can't use it. To hand a value **back** to whoever called the function, use `return`:

```python
def square(x):
    return x * x

result = square(5)
print(result)          # 25
print(square(3) + 1)   # 10
```

When Python reaches `return`, it **immediately exits** the function, and the call `square(5)` is replaced by the returned value, just like `5 * 5` is replaced by `25`.

The textbook calls these:

- **Fruitful functions:** return a value (`square`, `input`, `int`)
- **Void functions:** do something but return nothing (`greet`, `print`)

> **`print` vs `return`, one more time.** `print` is for the *human* looking at the screen. `return` is for the *program*, so it can keep working with the value. A very common beginner bug is to `print` inside a function and then try to use the result:
>
> ```python
> def bad_square(x):
>     print(x * x)
>
> y = bad_square(5)   # prints 25...
> print(y + 1)        # TypeError! y is None, because nothing was returned
> ```

## Scope: Variables Live Inside Their Function

When you create a variable inside a function (including parameters), it is **local** to that function. It is created when the function is called, and it is **destroyed when the function ends**.

```python
def make_total():
    total = 10 + 20
    print('Inside:', total)

make_total()
print('Outside:', total)
```

```
Inside: 30
NameError: name 'total' is not defined
```

`total` only existed while `make_total` was running. Outside of it, the name doesn't exist at all. The region of code where a variable can be used is called its **scope**.

This is a *feature*, not a limitation. It means each function is its own little self-contained world. You can use the variable name `total` in ten different functions and they will never interfere with each other.

So how do you get a value out of a function? **Return it**, and store it in a variable where you called the function:

```python
def make_total():
    total = 10 + 20
    return total

result = make_total()
print('Outside:', result)    # Outside: 30
```

And how do you get a value into a function? **Pass it as an argument.** Parameters and return values are the front door and back door of a function. They are the only (good) way for information to move in and out.

### Stack diagrams

The textbook (Section 3.9) gives a way to picture this, the **stack diagram**. Each function call gets its own box, called a **frame**, that holds its local variables. Frames are stacked in the order the functions were called, with the function that started everything at the top (the textbook labels it `__main__`). When a function returns, its frame is thrown away, along with every variable in it.

For example, while `square(5)` from earlier is running, the stack looks like this:

```
__main__   |  (variables created at the top level of the script)
square     |  x --> 5
```

Stack diagrams will matter even more in Module 2, when functions start calling themselves (recursion). Practice drawing one in the exercise below.

## Practice: The Function Chain

You'll write a program that computes the area of a rectangle three times, with each step of the work in its own function. Instead of one function doing everything, you'll build a **chain**: one function that hands its results to the next.

Create a script called `function_chain.py` with these three functions.

### 1. `display_area(length, width, area)`

A **void** function that only prints. It takes the three values as parameters and prints a sentence like:

```
A 4.0 by 2.5 rectangle has an area of 10.00
```

It should not ask for input and should not calculate anything.

### 2. `calculate_area(length, width)`

A **fruitful** function that only calculates. It takes `length` and `width` as parameters and **returns** the area. It should not print or ask for input.

### 3. `rectangle_report()`

The function that starts the chain. It:

1. Asks the user for a `length` and a `width` (as floats)
2. Calls `calculate_area(length, width)` and stores the returned value
3. Calls `display_area(length, width, area)` to show the result

### Then, at the bottom of the script

Call `rectangle_report()` **three times**.

Example run:

```
Enter the length: 4
Enter the width: 2.5
A 4.0 by 2.5 rectangle has an area of 10.00
Enter the length: 3
Enter the width: 3
A 3.0 by 3.0 rectangle has an area of 9.00
Enter the length: 10
Enter the width: 0.5
A 10.0 by 0.5 rectangle has an area of 5.00
```

The flow of data looks like this:

```
rectangle_report()
    | gets length, width from the user
    |
    |---> calculate_area(length, width) ---returns area---> back to rectangle_report
    |
    |---> display_area(length, width, area) ---prints---> screen
```

### Questions to answer (write them as comments in your script)

1. Inside `calculate_area`, try to `print(area)` after the function's `return` line. What happens, and why?
2. After the three calls at the bottom of the script, add `print(length)`. What error do you get? Which function did `length` belong to?
3. Could `calculate_area` call `input()` itself instead of receiving parameters? Why might keeping input, calculation, and output separate be a better design? (Hint: what if you later wanted to compute an area from numbers read from a file instead of typed by a person?)
4. Draw a stack diagram for the moment when `calculate_area` is running. How many frames are there, and which variables are in each?

When you're done, compare with [`sample_code/function_chain.py`](sample_code/function_chain.py).

## Wrapping Up

Functions let you:

- **Name** a group of statements, which makes your program easier to read
- **Write once, use many times**, so a fix in one place fixes it everywhere
- **Break a big problem into small pieces** you can write and test one at a time

That last point is exactly the "think big first, then color in the details" approach from the course introduction. Decide what the big steps are (input, calculate, output), give each one a function, and then fill in each function.

You now have everything you need for the module project.

**Next:** the module mini project, [Basic Savings Calculator](5_Project_Savings_Calculator.md)
