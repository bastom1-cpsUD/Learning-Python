# Project: Square Root Approximation

## Overview

How does a computer find a square root? It can't just look it up, since there are too many numbers. Instead, it can make a guess, improve it, and repeat until the guess is good enough.

In this project, you'll write a program that approximates square roots using **Newton's method**. Along the way, you'll run into one of the most important practical lessons in programming: on a computer, two decimal numbers that *should* be equal often aren't.

| Skill | Where it shows up |
|---|---|
| Functions (Module 1) | Splitting the work into small pieces |
| Conditionals (Guide 1) | Handling 0 as a special case |
| `while` loops (Guide 3) | Improving the guess until it's good enough |
| Input validation (Guide 3) | Rejecting negative numbers and text |

> The *Square Roots* section of Chapter 7 shows a short version of this loop. Read it for the idea, then close the book and build your own from the steps below.

## Background: Newton's Method

Say you want the square root of 9, and you guess 4.5. Now divide: $9 / 4.5 = 2$. If your guess had been exactly right, dividing would have given you the same number back. Instead:

- Your guess, 4.5, is too **big**.
- So $9 / 4.5 = 2$ is too **small**.
- The real answer is trapped somewhere between them, so try the **average**: $(4.5 + 2) / 2 = 3.25$.

That is a much better guess. That's the whole method. For a number $a$ and a guess $x$:

$$x_{\text{next}} = \frac{x + \frac{a}{x}}{2}$$

Repeat it, and the guesses close in on the answer very quickly:

| Step | Guess | Distance from 3 |
|---|---|---|
| Start | 4.5 | 1.5 |
| 1 | 3.25 | 0.25 |
| 2 | 3.0096153846... | about 0.0096 |
| 3 | 3.0000153600... | about 0.000015 |
| 4 | 3.0000000000393... | about 0.00000000004 |

**Try it by hand:** use a calculator (or the interpreter) to find the square root of 2, starting with a guess of 1. Write down the first three new guesses. You should get 1.5, then 1.41666..., then 1.41421...

So we know how to improve a guess. The harder question is: **when do we stop?**

## Background: Rounding Safety

The obvious answer is "stop when `guess * guess` equals the number." Let's test that idea. Before you run this, get ready to press `Ctrl + C`:

```python
number = 2
guess = 1.0
while guess * guess != number:
    guess = (guess + number / guess) / 2
print(guess)
```

It never finishes. The formula is right and the guess becomes extremely good, but the loop runs forever. Why?

### Floats are approximations

Try these in the interpreter:

```python
>>> 0.1 + 0.2
0.30000000000000004
>>> 0.1 + 0.2 == 0.3
False
```

Python isn't broken. A float is stored in a **limited amount of memory**, so it can only keep about 16 significant digits. You have the same problem on paper: you can't write all of $1/3$ as a decimal, so at some point you stop at 0.3333 and accept a small error. Computers count in binary, and in binary even 0.1 goes on forever and has to be rounded.

The square root of 2 has infinitely many digits, so no float is *exactly* right:

```python
>>> 1.414213562373095 * 1.414213562373095
1.9999999999999996
>>> 1.4142135623730951 * 1.4142135623730951
2.0000000000000004
```

Those two floats are neighbors, with nothing in between. One is slightly too small, the other is slightly too big, and neither one gives exactly 2. The condition `guess * guess != number` can never become `False`.

> **Never use `==` or `!=` to decide whether two calculated floats are equal.**

### The fix: epsilon

Instead of asking "are these *exactly* equal?", ask **"are these close enough?"** To do that, pick a tiny number that says how close is close enough. By tradition, it's called **epsilon** (the Greek letter $\varepsilon$, used in math for a very small amount):

$$|a - b| < \varepsilon$$

In plain English: two floats count as equal when the *distance* between them is smaller than epsilon.

The bars mean **absolute value**, which is `abs()` in Python. You need it because a distance can't be negative. Without it, `1 - 500` is `-499`, which is certainly less than epsilon, so your program would decide that 1 and 500 are equal!

### What do we compare?

When your guesses stop changing, you've gone as far as you can. So compare **each new guess to the one before it**. Once two guesses in a row are within epsilon of each other, stop. That is your loop's **termination condition**.

## Requirements

Your program must:

1. Define a constant named `EPSILON` near the top of the file. Start with `0.0000001`.
2. Have a function `close_enough(a, b)` that returns `True` if `a` and `b` are less than `EPSILON` apart.
3. Have a function `improve_guess(number, guess)` that applies Newton's formula **once** and returns the new guess.
4. Have a function `square_root(number)` that uses a `while` loop to improve the guess until two guesses in a row are close enough, and then returns the result. It must not use `math.sqrt` or `** 0.5`.
5. Never compare two floats with `==` or `!=` to decide when to stop.
6. Return `0.0` for the square root of 0, as a special case.
7. Validate the input. Keep asking until the user enters a number that is 0 or greater.
8. Print the result next to Python's own answer, with 10 decimal places (`:.10f`), in this format:

    ```
    =====Square Root Calculator=====
    Number: <number>
    My approximation: <your answer>
    Python's answer: <math.sqrt answer>
    ```

## Example Runs

```
Enter a number: hello
Please enter a number that is 0 or greater, such as 2 or 30.25.
Enter a number: -9
Please enter a number that is 0 or greater, such as 2 or 30.25.
Enter a number: 2
=====Square Root Calculator=====
Number: 2.0
My approximation: 1.4142135624
Python's answer: 1.4142135624
```

```
Enter a number: 0
=====Square Root Calculator=====
Number: 0.0
My approximation: 0.0000000000
Python's answer: 0.0000000000
```

## Suggested Approach

Start from [`templates/square_root.py`](templates/square_root.py). Write **one function at a time**, and test each one before you move on.

1. **`close_enough`.** `close_enough(1, 1.00000001)` should be `True`, and `close_enough(1, 1.1)` should be `False`. Also try `close_enough(1, 500)` and `close_enough(500, 1)`. Both should be `False`.
2. **`improve_guess`.** `improve_guess(9, 4.5)` should return `3.25`.
3. **`square_root`.** For the first guess, half of the number works well. Before you write the loop, find its three parts from Guide 3: what gets **set up**, what gets **checked**, and what gets **updated**? You need to keep track of *two* guesses, the old one and the new one.
4. **Watch it work.** Put a temporary `print` inside the loop to see each guess. Take it out when you're done.
5. **`get_number`.** Use the pattern from Guide 3. `is_number` is already in the template.
6. **`print_report`,** and then connect everything in `square_root_calculator`.

### Test your program

| Input | Expected (10 decimal places) | What it checks |
|---|---|---|
| `9` | 3.0000000000 | A perfect square |
| `2` | 1.4142135624 | An answer that never ends |
| `0.25` | 0.5000000000 | A number below 1, where the root is *bigger* than the number |
| `1000000` | 1000.0000000000 | A large number |
| `0` | 0.0000000000 | The special case |
| `-9`, `hello`, *(just press Enter)* | Asks again | Validation |

## Hints

- Watch your parentheses. `(guess + number / guess) / 2` is not the same as `guess + number / guess / 2`.
- **Is your loop running forever?** Press `Ctrl + C`, then check that *both* guesses are being updated, and in the right order. The old guess has to become the new guess *before* you calculate the next one.
- **Does it stop right away with a bad answer?** Check that your condition says "while **not** close enough."
- If the first guess is half of 0, what does `number / guess` try to do? (Checking `number == 0` is fine here. The number is exactly what the user typed, not the result of a calculation.)

## Questions to Answer

Write your answers as comments at the bottom of your file.

1. Change `EPSILON` to `1`, then `0.01`, then `0.0000001`, and find the square root of 50 each time. (Python's answer is 7.0710678119.) How does the result change?
2. What would happen if `EPSILON` were `0`? Look carefully at the `<` in your `close_enough`.
3. In Guide 2, you learned that every recursive call must move closer to the base case. What plays that role in this program?
4. `EPSILON` is defined once at the top. Why is that better than writing `0.0000001` directly inside the function?

## Extensions (optional)

- **Count the steps.** Show how many times the guess was improved. Which takes more steps, 50 or 1,000,000?
- **Make it recursive.** Write `square_root_recursive(number, guess)` with no loop. What is the base case? (Hint: you already wrote it.)
- **Cube roots.** Newton's formula for the cube root of $a$ is $x_{\text{next}} = \frac{2x + a / x^2}{3}$. How much of your program can you reuse?
- **When epsilon is too big.** Find the square root of `0.0000000000000001` (that's fifteen zeros after the decimal point, then a 1). The real answer is `0.00000001`. How far off is yours, and why? What could you compare instead, so that "close enough" depends on the size of the numbers?

## Submission Checklist

- [ ] The program runs with `python square_root.py` and no errors
- [ ] `EPSILON` is defined once, and `close_enough` uses it
- [ ] No floats are compared with `==` or `!=` to decide when to stop
- [ ] `square_root` doesn't use `math.sqrt` or `** 0.5`
- [ ] Every row of the test table gives the expected result
- [ ] The output matches the required format exactly
- [ ] The questions are answered in comments
- [ ] The code has comments explaining each step
