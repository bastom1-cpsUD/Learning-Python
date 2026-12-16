# Guide 2: Variables and Scripting

**Reading:** Think Python, Chapter 2: Variables, Expressions and Statements

## What You Will Do

- **Warm-up:** learn to move around your computer from the terminal
- Learn what a **script** is and how to run one
- Learn what a **variable** is and what assignment really does
- **Practice A:** write equations with variables and print the results
- **Practice B:** build and combine strings

---

## Warm-up: Terminal Navigation

To run a script, you need to tell the terminal *where* the file is. Your terminal is always "standing" inside one folder (also called a **directory**) on your computer. This is your **current working directory**. These commands let you look around and move.

> These are **bash** commands. They work in the macOS and Linux Terminal and in Git Bash on Windows. Most of them also work in Windows PowerShell.

| Command | What it does | Example |
|---|---|---|
| `pwd` | **P**rint **w**orking **d**irectory: shows where you are right now | `pwd` |
| `ls` | **L**i**s**t the files and folders in the current directory | `ls` |
| `cd folder` | **C**hange **d**irectory: move *into* a folder | `cd Documents` |
| `cd ..` | Move *up* one level, to the folder that contains this one | `cd ..` |
| `cd ~` | Go to your home folder | `cd ~` |
| `mkdir name` | **M**a**k**e a new **dir**ectory | `mkdir python_practice` |

### Two special names

- `.` (one dot) means "the folder I am in right now."
- `..` (two dots) means "the folder one level above me" (the **parent** directory).

So `cd ..` reads as "change directory to the parent." You can chain them: `cd ../..` goes up two levels.

### Try it

1. Open a terminal and run `pwd`. Where are you?
2. Run `ls`. Do the names look familiar? These are the same folders you see in your file explorer.
3. `cd` into your `Documents` folder (or `Desktop`), and run `pwd` again to confirm you moved.
4. Make a folder for this course: `mkdir python_practice`
5. Move into it: `cd python_practice`
6. Run `ls`. It should print nothing, since the folder is empty.
7. Run `cd ..` and then `pwd`. You should be back where you were in step 3.
8. Go back into `python_practice`. This is where you will save your scripts.

> **Tip:** Press `Tab` while typing a folder name and the terminal will try to finish it for you. Press the `Up` arrow to bring back the last command you ran.

> **Tip:** A folder name with spaces needs quotes: `cd "My Folder"`.

---

## What Is a Script?

In Guide 1, you used Python in **interactive mode**: one line at a time, run instantly, forgotten when you close it.

A **script** is a plain text file containing Python code, saved with the `.py` extension. When you run a script, Python reads the whole file and executes it from the **top line to the bottom line**, in order. This is called **script mode**.

### Writing your first script

1. Open a text editor. Any plain text editor works, but a code editor such as **VS Code** is recommended. (Do *not* use Microsoft Word or similar. They add hidden formatting that Python can't read.)
2. Type the following:

    ```python
    print('Hello, World!')
    print('This is my first script.')
    ```

3. Save the file as `hello.py` inside your `python_practice` folder.

### Running your script

In your terminal, make sure you are inside the folder that contains the file (use `pwd` and `ls` to check: you should see `hello.py` listed). Then run:

```bash
python hello.py
```

Output:

```
Hello, World!
This is my first script.
```

The general pattern is always:

```bash
python <name_of_file>.py
```

> **"No such file or directory"?** That almost always means your terminal is in a different folder than your file. Use `ls` to see what's in the current folder, and `cd` to get to the right one.

### One important difference from interactive mode

In the interpreter, typing `6 * 7` shows `42`. In a script, it **shows nothing**. The calculation happens, but in script mode Python only displays what you explicitly `print`. So in a script, write:

```python
print(6 * 7)
```

---

## Variables and Assignment

A **variable** is a name that refers to a value. You create one with an **assignment statement**:

```python
message = 'And now for something completely different'
n = 17
pi = 3.141592653589793
```

### What `=` really means

In math, `=` is a statement of fact: "these two things are equal." **In Python, `=` is an action.** It means:

> Evaluate the expression on the **right**, then make the name on the **left** refer to that value.

That is why this is perfectly valid Python, even though it's nonsense in math:

```python
x = 5
x = x + 1
print(x)   # 6
```

Python evaluates the right side first (`x + 1` is `5 + 1`, which is `6`), and *then* points `x` at the new value `6`. The old value is replaced.

It also means the order matters. This is an error:

```python
17 = n     # SyntaxError: the left side must be a name
```

A helpful mental picture (the textbook calls it a **state diagram**) is to draw each variable name with an arrow pointing to its value:

```
message --> 'And now for something completely different'
n       --> 17
pi      --> 3.141592653589793
```

### Rules for variable names

- Can contain letters, numbers, and underscores (`_`)
- Must **start** with a letter or underscore, not a number (`2cool` is illegal, `cool2` is fine)
- Are **case-sensitive** (`Total` and `total` are different variables)
- Cannot be one of Python's **keywords**, such as `class`, `if`, `for`, `def`, `return`, `True`
- By convention, use lowercase words joined by underscores: `interest_rate`, `first_name`

Choose names that describe what the value *means*. `hourly_wage` is much easier to understand later than `hw` or `x`.

### Expressions and statements

- An **expression** is a combination of values, variables, and operators that Python can evaluate down to a single value: `n + 25`, `pi * 2`, `42`.
- A **statement** is a unit of code that *does something*: `n = 17` (assignment) or `print(n)` (a print statement).

### Comments

As your scripts grow, leave notes for yourself (and others) explaining *why* the code does what it does. This is really important for understanding code later on in your career, and a healthy practice that should always be followed, even when code seems really simple. Anything after a `#` is a **comment**, and Python ignores it:

```python
# compute the percentage of the hour that has elapsed
minute = 45
percentage = (minute * 100) / 60   # percentage of an hour
```

---

## Practice A: Variables and Equations

Create a new script called `variables.py` in your `python_practice` folder. Do each of the following, then run the script with `python variables.py`.

1. **Rectangle.** Create variables `length` and `width` and give them any values. Create a variable `area` that is computed from `length` and `width`, and another called `perimeter`. Print both.
2. **Temperature.** Create a variable `fahrenheit` with a value of your choosing. Convert it to Celsius using

    $$C = \frac{5}{9}(F - 32)$$

    and store the result in a variable called `celsius`. Print it.
3. **Reassignment.** Create a variable `count = 10`. On the next lines, add 5 to it, then double it, then subtract 3, **reusing the same variable each time** (for example, `count = count + 5`). Before you run it, predict the final value. Print it to check.
4. **Order of operations.** Create `a = 4` and `b = 2`. Print `a + b * 2` and `(a + b) * 2`. Explain in a comment why they're different.

Printing more than one thing on a line is done with commas inside `print`:

```python
print('The area is', area)
```

When you're done, compare with [`sample_code/variables.py`](sample_code/variables.py).

---

## Practice B: String Manipulation

Variables can hold text (**strings**) just as easily as numbers. Two operators work on strings, but they mean something different than they do for numbers.

### `+` joins strings (concatenation)

```python
first = 'throat'
second = 'warbler'
print(first + second)        # throatwarbler
```

Notice there is no space. Python joins the strings *exactly* as they are. If you want a space, you have to add it:

```python
print(first + ' ' + second)  # throat warbler
```

### `*` repeats a string

```python
print('Spam' * 3)            # SpamSpamSpam
print('-' * 20)              # --------------------
```

One of the values must be a string and the other must be an integer.

### What you *can't* do

```python
'chinese' - 'food'           # TypeError
'eggs' / 'easy'              # TypeError
'Age: ' + 21                 # TypeError: can only concatenate str (not "int") to str
```

The last one trips up almost everyone. `+` between a string and a number is ambiguous to Python: should it do math or join text? It refuses to guess. Convert the number to a string first with `str()`:

```python
print('Age: ' + str(21))     # Age: 21
```

### Your turn

Create a new script called `strings.py`:

1. Create variables `first_name` and `last_name` with your name. Concatenate them into a variable `full_name` **with a space in the middle**, and print it.
2. Create a variable `greeting = 'Hello, '`. Print `greeting` joined with `full_name` and an exclamation point.
3. Use `*` to make a line of 30 `=` signs, store it in a variable called `border`, and print a "banner": the border, your full name, then the border again.
4. Make a variable `laugh = 'ha'` and use `*` to print `hahahahaha`.
5. Create `year = 2025` (an integer). Print the sentence `The year is 2025` using `+`. (Hint: you'll need `str()`.)
6. **Challenge:** What do you think `'ab' * 3 + 'c'` produces? What about `('ab' + 'c') * 3`? Predict, then check.

When you're done, compare with [`sample_code/strings.py`](sample_code/strings.py).

---

## Wrapping Up

You can now write a script, save it, navigate to it, and run it. You know that `=` is an action, not a statement of equality, and that `+` and `*` behave differently on numbers and strings.

But every one of these scripts does the *exact same thing* each time it runs, because all of the values are typed directly into the code. In the next guide, you'll learn how to let the **user** supply the values.

**Next:** Continue straight to [Guide 3: Input and Output](3_Input_and_Output.md).
