# Guide 1: Hello World and the Interpreter

**Reading:** Think Python, Chapter 1: The Way of the Program

## What You Will Do

- Open a terminal and check which version of Python you have
- Start the Python **interpreter**
- Run your very first program: Hello, World!
- Use the interpreter as a calculator

## Step 1: Open a Terminal

A **terminal** (also called a command line or shell) is a window where you type commands to your computer instead of clicking on things.

- **macOS:** open the *Terminal* app (press `Cmd + Space` and type "Terminal").
- **Linux:** open your *Terminal* application.
- **Windows:** open *Git Bash* if you have it installed, otherwise *PowerShell* or *Command Prompt*.

You should see a **prompt** waiting for you, usually ending in `$` (or `>` on Windows). The prompt means "I'm ready, type a command."

## Step 2: Check Your Python Version

Type the following and press Enter:

```bash
python --version
```

You should see something like:

```
Python 3.12.4
```

If you get an error such as `command not found`, or the version starts with `2`, try `python3` instead:

```bash
python3 --version
```

On Windows, you may also try `py --version`.

> **Why does the version matter?** Python 2 and Python 3 are different languages in a few small but important ways (for example, how `print` and `/` work). This course, and the textbook, use **Python 3**. Whichever command printed a version starting with `3` (`python`, `python3`, or `py`) is the one you should use for the rest of the course. The guides will write `python`. Substitute your own command if it is different.

## Step 3: Start the Interpreter

Now type the command by itself, with nothing after it:

```bash
python
```

You will see a few lines of information and then a new prompt:

```
Python 3.12.4 (main, ...)
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

The `>>>` is the **Python prompt**. You are no longer talking to your terminal, you are talking directly to Python. This is the **interpreter**.

### What is the interpreter?

The interpreter is a program that reads Python code and runs it. When you use it this way (called **interactive mode**), it works one line at a time, in real time:

1. You type a line of code and press Enter.
2. Python immediately **reads** it, **evaluates** it, and **prints** the result.
3. It goes back to waiting for your next line.

This cycle is often called a **REPL** (Read, Evaluate, Print, Loop). Think of it as having a conversation with Python. You say something, it answers right away.

## Step 4: Hello, World!

It is a tradition that the first program you write in any new language prints the words "Hello, World!". At the `>>>` prompt, type:

```python
>>> print('Hello, World!')
Hello, World!
```

Congratulations, you are a programmer!

A few things to notice:

- `print` is a **function**, a named piece of code that does a job. Its job is to display a value on the screen.
- The parentheses `( )` tell Python to run (or **call**) the function, and what goes inside them is what you are giving it.
- The quotation marks mark the start and end of the text. They do not appear in the output. Text in quotes is called a **string**. Single quotes `'...'` and double quotes `"..."` both work.

Try printing a few other messages of your own.

## Step 5: The Interpreter as a Calculator

Because the interpreter evaluates whatever you type and shows the answer, it makes a great calculator. Try each of these:

```python
>>> 40 + 2
42
>>> 43 - 1
42
>>> 6 * 7
42
>>> 84 / 2
42.0
>>> 6 ** 2
36
```

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Addition | `40 + 2` | `42` |
| `-` | Subtraction | `43 - 1` | `42` |
| `*` | Multiplication | `6 * 7` | `42` |
| `/` | Division | `84 / 2` | `42.0` |
| `**` | Exponent (power) | `6 ** 2` | `36` |
| `//` | Floor division (divide, then round down) | `7 // 2` | `3` |
| `%` | Modulus (remainder after division) | `7 % 2` | `1` |

### Things worth noticing

**Division always gives a decimal.** `84 / 2` gives `42.0`, not `42`. Python has two different **types** of numbers:

- **Integers** (`int`): whole numbers like `42` or `-7`
- **Floating-point numbers** (`float`): numbers with a decimal point like `42.0` or `3.14`

The `/` operator always produces a float, even when the answer is a whole number. You can ask Python what type a value is:

```python
>>> type(42)
<class 'int'>
>>> type(42.0)
<class 'float'>
>>> type('Hello, World!')
<class 'str'>
```

**`^` is not exponent.** In many calculators `^` means "to the power of", but in Python it means something completely different (a bitwise operation you won't need for a long time). Use `**`.

```python
>>> 6 ^ 2
4
```

No error, just a wrong answer. Errors like this, where the program runs but does the wrong thing, are called **semantic errors**, and they are the sneakiest kind of bug.

**Order of operations still applies.** Python follows the same rules you learned in math class (exponents, then multiplication and division, then addition and subtraction). Use parentheses when in doubt:

```python
>>> 2 + 3 * 4
14
>>> (2 + 3) * 4
20
```

### Practice

Use the interpreter to answer the following. Write down what you *expect* before pressing Enter, then compare.

1. How many seconds are there in 42 minutes and 42 seconds?
2. What is `17 // 5` and what is `17 % 5`? How do the two answers relate to `17 / 5`?
3. What is `2 ** 10`? What about `2 ** 0.5`?
4. What happens if you type `5 / 0`? Read the error message. What is it telling you?
5. What does `type(7 / 7)` return, and why?

## Step 6: Leaving the Interpreter

To exit the interpreter and go back to your normal terminal prompt, type:

```python
>>> exit()
```

(Or press `Ctrl + D` on macOS/Linux, `Ctrl + Z` then Enter on Windows.)

## Wrapping Up: Where the Interpreter Falls Short

The interpreter is a fantastic tool. It is perfect for quick calculations, testing a small idea, or checking how something works. But think about what happens when you close it: **everything you typed is gone**. And since every line runs as soon as you press Enter, you can't write a long set of instructions, look them over, fix a mistake on line 3, and then run the whole thing again.

Real programs need to do more rigorous things: many steps in a row, decisions, reusable pieces, and they need to be run again tomorrow without retyping. That can't be done comfortably by typing in real time.

The solution is to write your code in a **file** and have Python run the whole file at once. This is called **scripting**, and it is the first thing you will learn in the next guide.

**Next:** Read Chapter 2 of Think Python, then continue to [Guide 2: Variables and Scripting](2_Variables_and_Scripting.md).
