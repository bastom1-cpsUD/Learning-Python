# Guide 1: Conditionals

**Reading:** Think Python, Chapter 5: Conditionals and Recursion

> Chapter 5 covers two big ideas. This guide uses the first half (boolean expressions and conditionals). Guide 2 uses the second half (recursion), so don't worry if that part hasn't clicked yet. A few of the chapter's exercises use the `turtle` module from Chapter 4, which we haven't covered, so you can skip those.

## What You Will Do

- Write **boolean expressions**, which are questions with a `True` or `False` answer
- Use `if`, `elif`, and `else` to make a program choose what to do
- **Exhibit:** build a simple grade calculator, one step at a time
- **Practice A:** solve simple problems with conditionals
- Learn how to tell when a problem needs `and`, `or`, or `not`
- **Practice B:** solve problems that need more than one condition

## Why Conditionals?

Every program you wrote in Module 1 ran the same lines in the same order every time. The *values* could change, but the *path* through the code never did.

Real problems have decisions in them. *If* the score is at least 90, the grade is an A. *If* the password is wrong, don't open the account. A **conditional** lets your program ask a question and pick which lines to run based on the answer.

## Boolean Expressions: Asking a Question

A **boolean expression** is an expression that evaluates to either `True` or `False`. Try these in the interpreter:

```python
>>> 5 > 3
True
>>> 5 == 6
False
>>> 7 % 2 == 0
False
```

| Operator | Question it asks |
|---|---|
| `x == y` | Is `x` equal to `y`? |
| `x != y` | Is `x` different from `y`? |
| `x > y` | Is `x` greater than `y`? |
| `x < y` | Is `x` less than `y`? |
| `x >= y` | Is `x` greater than **or equal to** `y`? |
| `x <= y` | Is `x` less than **or equal to** `y`? |

> **`=` vs `==`.** One equal sign is an *action*: "make this name refer to that value." Two equal signs are a *question*: "are these the same?" Mixing them up is one of the most common beginner mistakes.

The third example uses the **modulus** operator, `%`, which gives the remainder of a division. `7 % 2` is `1`, so 7 is not even. "Is the remainder zero?" is the standard way to ask "does this divide evenly?"

## `if`, `else`, and `elif`

**One branch.** The indented body runs only when the condition is `True`. Otherwise Python skips it.

```python
if temperature > 100:
    print('Warning: too hot!')
```

**Two branches.** Exactly one of them runs.

```python
if number % 2 == 0:
    print('even')
else:
    print('odd')
```

**Many branches.** `elif` is short for "else if."

```python
if number > 0:
    print('positive')
elif number < 0:
    print('negative')
else:
    print('zero')
```

Python checks the conditions **from top to bottom** and runs the **first** branch whose condition is `True`. Then it skips the rest, even if a later condition would also have been `True`. That one rule explains most conditional bugs, as you're about to see.

---

## Exhibit: A Simple Grade Calculator

**The problem:** ask the user for a score from 0 to 100 and print the letter grade.

| Score | Grade |
|---|---|
| 90 and up | A |
| 80 up to 90 | B |
| 70 up to 80 | C |
| 60 up to 70 | D |
| Below 60 | F |

Create a file called `grade_calculator.py` and build it along with the guide.

### Step 1: List the cases before you code

The table already does this for us. There are five possible outcomes, and each score belongs to exactly one of them. When only one outcome can happen, you want a single `if`/`elif`/`else` chain.

### Step 2: Write the function

```python
def letter_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'
```

The B branch only asks `score >= 80`. Why don't we also need to check that the score is below 90? Because Python only reaches that line if `score >= 90` was already `False`. Each `elif` gets to assume that everything above it failed.

### Step 3: See why the order matters

Here is the same idea with the order flipped. **Before you run it**, predict what `broken_grade(95)` returns.

```python
def broken_grade(score):
    if score >= 60:
        return 'D'
    elif score >= 70:
        return 'C'
    elif score >= 80:
        return 'B'
    elif score >= 90:
        return 'A'
    else:
        return 'F'
```

It returns `'D'`. 95 is at least 60, so the first branch wins and Python never looks at the others. In this function, nobody can ever earn a C, B, or A.

> **Rule of thumb:** when conditions overlap, put the strictest one first.

### Step 4: Handle scores that make no sense

What does `letter_grade(250)` return? It says `'A'`, because 250 is at least 90. And `letter_grade(-10)` says `'F'`. The code did exactly what we asked, but we never told it what a *valid* score is.

A score is invalid if it is below 0 **or** above 100. Either problem is enough on its own, so we need the word `or`:

```python
score = float(input('Enter your score (0-100): '))

if score < 0 or score > 100:
    print('That is not a valid score.')
else:
    print(f'Your grade is {letter_grade(score)}.')
```

Example runs:

```
Enter your score (0-100): 87.5
Your grade is B.
```

```
Enter your score (0-100): 250
That is not a valid score.
```

### Step 5: Test the edges

Bugs in conditionals like to hide at the **boundaries**, where one case turns into the next. Test `90`, `89.9`, `60`, `59.9`, `0`, `100`, `-1`, and `101`. If those all work, the numbers in between almost certainly do too.

The finished program is in [`sample_code/grade_calculator.py`](sample_code/grade_calculator.py).

---

## Practice A: Simple Conditionals

Create a script called `conditionals_practice.py`. Write each problem as its own function, and call it with several values to test it.

1. **Even or odd.** Write `even_or_odd(number)` that returns `'even'` or `'odd'`.
2. **Pass or fail.** Write `pass_or_fail(score)` that returns `'pass'` for a score of 60 or higher and `'fail'` otherwise.
3. **State of water.** Write `water_state(celsius)` that returns `'solid'` at 0 degrees or below, `'gas'` at 100 degrees or above, and `'liquid'` in between. Which values are your boundaries?
4. **Larger of two.** Write `larger(a, b)` that returns the larger number, without using Python's built-in `max`. What does yours do when the two numbers are equal? Is that okay?
5. **Grades with a plus.** Go back to your `grade_calculator.py` and change `letter_grade` so that 97 and up is an `'A+'`. Where in the chain does the new branch have to go, and why?

---

## Combining Conditions: `and`, `or`, `not`

Sometimes one question isn't enough. **Logical operators** join boolean expressions into a bigger one.

| `A` | `B` | `A and B` | `A or B` |
|---|---|---|---|
| `True` | `True` | `True` | `True` |
| `True` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` |
| `False` | `False` | `False` | `False` |

`not` flips a single value: `not True` is `False`, and `not False` is `True`.

### How do I know which one I need?

Say the rule out loud in plain English, then ask yourself:

| Ask yourself | Use | Example rule |
|---|---|---|
| Does **every** condition have to be true? | `and` | To pass, you need a 60 average *and* you must have taken the final. |
| Is **any one** of them enough? | `or` | You get in free if you are a student *or* a member. |
| Do I care that something is **not** the case? | `not` | You can enter if the lab is *not* closed. |

```python
if average >= 60 and took_final:
    print('You pass the course.')

if is_student or is_member:
    print('Admission is free.')

if not lab_closed:
    print('Come on in.')
```

Variables such as `took_final` hold `True` or `False` directly, so there's no need to write `took_final == True`.

### Inside a range vs. outside a range

This pattern comes up constantly:

- **Inside** a range uses `and`: the value has to be above the bottom **and** below the top.
- **Outside** a range uses `or`: the value is below the bottom **or** above the top.

```python
if score >= 0 and score <= 100:    # inside: valid
if score < 0 or score > 100:       # outside: invalid
```

These two are exact opposites. Look at what changed: `>=` became `<`, `<=` became `>`, and `and` became `or`.

> **What if you pick the wrong one?** `score < 0 and score > 100` can *never* be true, since no number is both. `score >= 0 or score <= 100` is *always* true. Python won't complain about either one. Your program will just quietly do the wrong thing, which is why you should test values on both sides.

### Two common mistakes

**Each side needs to be a complete question.** In English, we say "if the day is Saturday or Sunday." Python needs the whole thing spelled out:

```python
if day == 'Saturday' or 'Sunday':           # WRONG: always True
if day == 'Saturday' or day == 'Sunday':    # right
```

The first version is always true because Python treats any non-empty string, such as `'Sunday'`, as true.

**Mixing `and` with `or`.** Python does `and` before `or`, much like `*` before `+`. Don't make your reader remember that. Use parentheses:

```python
if has_training and (is_daytime or has_supervisor):
```

---

## Practice B: More Than One Condition

Add these to `conditionals_practice.py`. **For each one, first write the rule as a comment in plain English and decide whether it needs `and`, `or`, `not`, or a mix.** We haven't told you which on purpose.

1. **Course credit.** Write `earns_credit(score, attendance)`. A student earns credit with a score of at least 70 and an attendance of at least 80 percent. Return `True` or `False`.
2. **Free shipping.** Write `free_shipping(total, is_member)`. An order ships free when the total is $50 or more, and members always get free shipping.
3. **Freezer alarm.** A lab freezer should stay from -90 to -70 degrees. Write `freezer_alarm(temperature)` that returns `True` when the alarm should go off.
4. **Lab access.** Write `can_use_lab(has_training, is_daytime, has_supervisor)`. Nobody gets in without training. A trained person can use the lab in the daytime, or at any hour if a supervisor is there.
5. **Weekday.** Write `is_weekday(day)`, where `day` is a string such as `'Monday'`. Return `True` for any day other than Saturday and Sunday. Can you do it without listing all five weekdays?
6. **Challenge: leap years.** A year is a leap year if it is divisible by 4, except for years divisible by 100, which are not leap years unless they are also divisible by 400. Write `is_leap_year(year)`. Test it with 2024 (yes), 2023 (no), 1900 (no), and 2000 (yes).

> **Hint:** a comparison already *is* `True` or `False`, so you can return it directly: `return score >= 60`. There's no need for an `if` that returns `True` and an `else` that returns `False`.

### Questions to answer (write them as comments in your script)

1. In the freezer problem, what would go wrong if you swapped your logical operator for the other one?
2. In the lab access problem, what changes if you remove the parentheses? Find a set of inputs where the answer comes out wrong.

When you're done, compare with [`sample_code/conditionals_practice.py`](sample_code/conditionals_practice.py).

## Wrapping Up

Your programs can now make decisions:

- A **boolean expression** asks a question, and an `if` acts on the answer
- In an `if`/`elif`/`else` chain, only the **first** true branch runs, so order matters
- `and` needs everything to be true, `or` needs at least one, and `not` flips the answer

Next, you'll use a conditional for something surprising: deciding when a function should stop calling *itself*.

**Next:** Read Chapter 6 of Think Python and look back at the recursion sections of Chapter 5, then continue to [Guide 2: Recursion](2_Recursion.md).
