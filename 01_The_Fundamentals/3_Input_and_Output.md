# Guide 3: Input and Output

**Reading:** No new reading. This guide continues the Chapter 2 material. (Optional: Think Python Section 5.11, Keyboard Input, is a one-page preview of the same idea.)

## What You Will Do

- Learn how a program shows information to the user (**output**)
- Learn how a program gets information from the user (**input**)
- Learn why input always arrives as a string, and how to convert it into a number
- **Practice:** write a program that greets the user by name and age

## Why Input and Output?

So far, every program you've written has done the exact same thing every time it runs. That's not very useful. Most programs exist to *interact* with someone: a calculator needs numbers, a game needs moves, a website needs what you type into a search bar.

- **Output** is information the program sends *out* to the user. For now, that means text printed on the screen.
- **Input** is information the user sends *in* to the program. For now, that means text typed on the keyboard.

Together, they turn a program from a fixed list of instructions into something people can actually use.

## Output with `print()`

You've already been using `print()`. A few more things it can do:

```python
print('Hello')                    # one value
print('Hello', 'there')           # several values, separated by a space: Hello there
print('Total:', 5 + 3)            # mix strings and numbers: Total: 8
print()                           # an empty line
```

### f-strings: the cleanest way to mix text and values

Joining strings with `+` gets messy quickly, especially when numbers are involved (remember the `str()` problem from Guide 2). Python has a better tool, the **f-string**. Put an `f` right before the opening quote, then put any variable or expression inside curly braces `{ }`:

```python
name = 'Ada'
age = 36
print(f'{name} is {age} years old.')          # Ada is 36 years old.
print(f'Next year, {name} will be {age + 1}.') # Next year, Ada will be 37.
```

Python replaces each `{...}` with its value, converting numbers to text for you automatically.

You can also control how numbers are displayed. `:.2f` means "show as a float with 2 decimal places", which is very handy for money:

```python
price = 19.5
print(f'Price: ${price:.2f}')     # Price: $19.50
```

## Input with `input()`

The `input()` function pauses the program, waits for the user to type something and press Enter, and then gives back whatever they typed:

```python
name = input('What is your name? ')
print('Nice to meet you,', name)
```

Running it:

```
What is your name? Grace
Nice to meet you, Grace
```

The text inside the parentheses is the **prompt**. It's shown to the user so they know what to type. Notice the space at the end of `'What is your name? '`. Without it, the user's typing would be jammed right up against the question mark.

## Getting a Number: Input Is Always a String

Here's the most important thing in this guide. **`input()` always returns a string**, even if the user types digits. Watch what happens:

```python
age = input('How old are you? ')
print(age + 1)
```

```
How old are you? 20
TypeError: can only concatenate str (not "int") to str
```

The user typed `20`, but Python stored the *text* `'20'`, not the *number* `20`. To Python, `'20'` is just two characters, a `2` and a `0`, no more a number than `'hi'` is.

To use it as a number, **convert** it:

| Function | Converts to | Example |
|---|---|---|
| `int()` | Integer | `int('20')` gives `20` |
| `float()` | Floating-point number | `float('3.5')` gives `3.5` |
| `str()` | String | `str(20)` gives `'20'` |

The usual pattern is to wrap the `input()` call directly inside the conversion:

```python
age = int(input('How old are you? '))
print(age + 1)   # 21
```

Read this from the inside out: `input(...)` runs first and returns a string, then `int(...)` converts that string to an integer, and then the integer is assigned to `age`.

Use `int()` for whole numbers (age, number of items) and `float()` for anything that might have a decimal (price, temperature, interest rate).

### What if the user types something that isn't a number?

```python
>>> int('twenty')
ValueError: invalid literal for int() with base 10: 'twenty'
>>> int('3.5')
ValueError: invalid literal for int() with base 10: '3.5'
```

The program crashes. Handling bad input gracefully is something you'll learn later in the course. For now, just be aware of it, and type sensible values when testing.

## Putting It Together

A complete small program with input, processing, and output:

```python
# ask for two numbers and show their sum
a = float(input('Enter a number: '))
b = float(input('Enter another number: '))
total = a + b
print(f'{a} + {b} = {total}')
```

Almost every program you'll write follows this same basic shape:

1. **Input:** get data from the user
2. **Process:** do something with it
3. **Output:** show the result

Keep this shape in mind. It comes back in the next guide and in the project.

## Practice: Greeting Program

Create a script called `greeting.py` that:

1. Asks the user for their **name** (a string)
2. Asks the user for their **age** (convert it to an `int`)
3. Prints: `Hello <name>, you are <age> years old.`

Example run:

```
What is your name? Grace
How old are you? 20
Hello Grace, you are 20 years old.
```

### Extensions (optional)

Once the basic version works, try adding:

- A line that tells them how old they will be in 10 years.
- A line that tells them roughly how many days old they are (`age * 365`).
- A border made with `'*' * 30` above and below the greeting.

When you're done, compare with [`sample_code/greeting.py`](sample_code/greeting.py).

## Wrapping Up

Your programs can now hold a conversation: ask questions, do something with the answers, and report back. But imagine you want to ask the same kind of question and do the same calculation three times. You'd end up copying and pasting the same lines over and over. In the next guide, you'll learn a much better way: **functions**.

**Next:** Read Chapter 3 of Think Python, Sections 3.1 to 3.8 (stop at 3.9, Stack Diagrams), then continue to [Guide 4: Functions](4_Functions.md).
