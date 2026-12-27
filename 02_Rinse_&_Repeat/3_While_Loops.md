# Guide 3: While Loops

**Reading:** Think Python, Chapter 7: Iteration

> The *Square Roots* section of Chapter 7 introduces the idea behind this module's final project. Pay close attention to it, but don't worry about mastering it yet.

## What You Will Do

- Repeat work with a `while` loop
- Learn why loops can run forever, and how a **termination condition** prevents it
- **Practice A:** use while loops to print out numbers
- **Practice B:** use while loops to check input and repeat a question until the answer is acceptable
- **Practice C:** go back to your savings calculator, break it on purpose, and then fix it

## The `while` Loop

In Guide 2, a function repeated work by calling itself. Doing something over and over is called **iteration**, and Python has a tool made just for it:

```python
n = 3
while n > 0:
    print(n)
    n = n - 1
print('Blastoff!')
```

```
3
2
1
Blastoff!
```

A `while` loop looks like an `if`, but when the body finishes, Python goes **back up** and asks the question again:

1. Check the condition.
2. If it's `False`, leave the loop and continue below it.
3. If it's `True`, run the body, then go back to step 1.

Most loops have three parts. When you write one, find all three:

| Part | In the example | What happens if you forget it |
|---|---|---|
| **Set up** a variable before the loop | `n = 3` | `NameError`: `n` doesn't exist yet |
| **Check** it in the condition | `while n > 0:` | The loop doesn't know when to stop |
| **Update** it inside the body | `n = n - 1` | The loop never stops |

## Loops Can Go On Forever

Here's the same loop with one line missing. Run it, and be ready to press **`Ctrl + C`**, which stops a running program:

```python
n = 3
while n > 0:
    print(n)
```

It prints `3` forever. Nothing in the body changes `n`, so `n > 0` is always `True`. This is an **infinite loop**.

You've seen this problem before. A loop needs a **termination condition** for the same reason a recursive function needs a base case:

| | Recursion | `while` loop |
|---|---|---|
| **What stops it** | The base case | The condition becoming `False` |
| **What moves it toward stopping** | Calling itself on a *smaller* input | *Updating* a variable in the body |
| **If you get it wrong** | Python stops it with a `RecursionError` | **Nothing stops it.** It runs until you press `Ctrl + C` |

That last row matters. Recursion uses up the stack, so Python eventually notices. A loop doesn't pile up frames, so Python will happily let it run all day.

> **Before you run any loop, ask:** what makes this condition `False`? And does the body get me closer to that every time around?

A termination condition can also exist and still be missed. What does this one do?

```python
n = 5
while n != 0:
    n = n - 2
```

`n` goes 5, 3, 1, -1, -3... It skips right over 0, just like `sum_evens(5)` did in Guide 2. Writing `while n > 0` is safer.

---

## Practice A: Printing Numbers

Create a script called `while_loops.py`. Use a `while` loop for each problem.

1. **Count up.** Print the numbers 1 to 10.
2. **Count down.** Print the numbers 10 to 1, then `Liftoff!`.
3. **Even numbers.** Print the even numbers from 2 to 20. Can you do it without an `if`?
4. **Running total.** Add up the numbers from 1 to 100 and print only the final total. (Hint: you need *two* variables, one to count and one to hold the total so far. You should get 5050.)
5. **Choose your own stop.** Ask the user for a whole number, then print from 1 up to that number. What happens if they enter 0? Why?

### Questions to answer (write them as comments in your script)

1. In problem 1, what happens if you put the update (`n = n + 1`) *above* the `print`? Try it.
2. Will each of these stop? Decide **before** running them, and keep `Ctrl + C` ready.

    ```python
    # Loop A
    x = 1
    while x < 100:
        x = x * 2

    # Loop B
    x = 0
    while x < 100:
        x = x * 2

    # Loop C
    x = 10
    while x > 0:
        x = x + 1
    ```

When you're done, compare with [`sample_code/while_loops.py`](sample_code/while_loops.py).

---

## Practice B: Checking Input

So far, we've trusted the user to type something sensible. With an `if`, you can notice a bad answer (as in the grade calculator). With a `while`, you can **keep asking until you get a good one**. This is called **input validation**.

### The pattern

```python
score = float(input('Enter your score (0-100): '))
while score < 0 or score > 100:
    print('The score has to be from 0 to 100. Try again.')
    score = float(input('Enter your score (0-100): '))
print(f'Thank you! You entered {score}.')
```

```
Enter your score (0-100): 250
The score has to be from 0 to 100. Try again.
Enter your score (0-100): -5
The score has to be from 0 to 100. Try again.
Enter your score (0-100): 88
Thank you! You entered 88.0.
```

Find the three parts: the first `input` **sets up** `score`, the condition **checks** it, and the second `input` **updates** it.

- **The condition describes a *bad* answer.** The loop means "while the answer is bad, ask again." When the loop ends, you *know* the answer is good.
- **The question has to be asked again inside the loop.** Without that, `score` never changes, and you get an infinite loop.

### Your turn

Create a script called `input_validation.py`:

1. **Positive number.** Write a function `ask_positive()` that keeps asking for a number until it is greater than 0, and then **returns** it.
2. **Yes or no.** Write `ask_yes_no(question)` that keeps asking the question until the user types `yes` or `no`, and returns the answer. Do you need `and` or `or`? Say it out loud first: the answer is bad when it is not `yes` ___ it is not `no`.
3. **Quiz question.** Ask "What is 7 times 8?" and repeat the question until the answer is right. Count the attempts, and print how many it took.
4. **Challenge: three strikes.** Change the quiz so that the user gets at most 3 attempts. The loop now has *two* reasons to stop. Afterward, how do you know which one it was?

### What about answers that aren't numbers?

Run `ask_positive()` and type `hello`. It crashes with a `ValueError` before your loop gets a chance to check anything, because `float('hello')` fails. We have to check the text **before** converting it. Here is a small function that does that:

```python
def is_number(text):
    """Return True if text looks like a number that is 0 or greater."""
    return text.replace('.', '', 1).isdecimal()
```

It ignores up to one decimal point, then asks whether everything left is a digit. Strings are the topic of Module 3, so **for now you can treat this function as a tool**. You don't need to know how it works inside, only what it gives back:

| Call | Result |
|---|---|
| `is_number('1000')` | `True` |
| `is_number('4.5')` | `True` |
| `is_number('hello')` | `False` |
| `is_number('')` | `False` |
| `is_number('-5')` | `False` (the minus sign isn't a digit) |
| `is_number('1,000')` | `False` (neither is the comma) |

Now keep the answer as text until you know it's safe to convert:

```python
text = input('Enter a number: ')
while not is_number(text):
    print('That is not a number I can use. Try again.')
    text = input('Enter a number: ')
number = float(text)
```

What if you need a second check too, such as a maximum? Join them with `or`, **in this order**:

```python
while not is_number(text) or float(text) > 100:
```

Python reads `or` from left to right and stops as soon as it knows the answer. If `text` is `'hello'`, the left side is already `True`, so Python never tries `float('hello')`. This is called **short-circuiting**. If you swapped the two sides, the program would crash again.

5. **Upgrade.** Change `ask_positive()` so that it survives `hello`, an empty answer, `-5`, and `0`.

When you're done, compare with [`sample_code/input_validation.py`](sample_code/input_validation.py).

---

## Practice C: Fix Your Savings Calculator

Time to go back to a program you already finished: your `savings_calculator.py` from the [Module 1 project](../01_The_Fundamentals/5_Project_Savings_Calculator.md). It works when the user behaves. What if they don't?

### Step 1: Break it on purpose

Before changing anything, run your calculator four times and enter these **wrong** values. Write down what happens each time.

| Run | Name | Balance | Rate (in percent) | What happened? |
|---|---|---|---|---|
| 1 | Grace | `-1000` | `4.5` | |
| 2 | Grace | `1000` | `-5` | |
| 3 | Grace | `1000` | `450` | |
| 4 | Grace | `hello` | | |

Run 3 should look something like this:

```
What is your name? Grace
What is your current balance? 1000
What is your yearly interest rate (in percent)? 450
=====Savings Calculator====
Hello, Grace. Your balance will be the following:
after 1 years: 87574.18
after 5 years: 5150867172830.30
after 10 years: 26531432632140850790400.00
```

The user probably meant `4.50` and missed the decimal point. The program told them, with total confidence, that they'll have more money than exists on Earth.

**Which is worse, run 3 or run 4?** Run 4 crashes, which is annoying, but at least you know something went wrong. Runs 1 to 3 give a wrong answer that *looks* like a right one. Your formula is correct in all of them. The problem is what went into it. Programmers have a saying for this: **garbage in, garbage out.**

### Step 2: Decide what "valid" means

Write your rules in plain English before you write any code. Use these:

- The **name** can't be empty.
- The **balance** must be a number that is 0 or greater.
- The **rate** must be a number from 0 to 100.

### Step 3: Add the checks

**Make these changes in your own `savings_calculator.py`.** This is part of the module, not an optional extra.

1. Copy `is_number` into your file.
2. Write a function `get_name()` that keeps asking until the name isn't empty, then returns it. (An empty string is written `''`.)
3. Write a function `get_balance()` that keeps asking until the balance is valid, then returns it as a `float`.
4. Write a function `get_rate()` that does the same for the rate, then returns it **as a decimal** (so 4.5 percent is returned as `0.045`).
5. Replace the `input()` lines in your main function with calls to these three functions.

Each time you reject an answer, tell the user *what you expected*. "The rate must be a number from 0 to 100" is helpful. "Error" is not.

> Notice what you **don't** have to touch: the formula and the report. In Module 1, you kept input, calculation, and output in separate functions. This is where that pays off.

### Step 4: Test it again with false values

Run your new version and try to break it again. Every wrong value should get a helpful message and another chance.

| Question | Wrong values to try | Right values that must still work |
|---|---|---|
| Name | *(just press Enter)* | `Grace` |
| Balance | `-1000`, `hello`, *(just press Enter)*, `1,000` | `0`, `1000`, `1000.50` |
| Rate | `-5`, `450`, `100.1`, `abc` | `0`, `4.5`, `100` |

Example run:

```
What is your name? 
Please enter a name.
What is your name? Grace
What is your current balance? hello
The balance must be a number that is 0 or greater, such as 1000 or 250.75.
What is your current balance? -1000
The balance must be a number that is 0 or greater, such as 1000 or 250.75.
What is your current balance? 1000
What is your yearly interest rate (in percent)? 450
The rate must be a number from 0 to 100, such as 4.5.
What is your yearly interest rate (in percent)? 4.5
=====Savings Calculator====
Hello, Grace. Your balance will be the following:
after 1 years: 1046.02
after 5 years: 1252.31
after 10 years: 1568.27
```

The final numbers match the original project, so you know the checks didn't break anything that used to work.

### Checklist

- [ ] I ran the **old** version with wrong values and wrote down what happened
- [ ] My calculator now checks the name, the balance, and the rate
- [ ] Every wrong value in the Step 4 table gets a helpful message and another try
- [ ] Every right value in the Step 4 table is accepted
- [ ] `Grace`, `1000`, `4.5` still gives `1046.02`, `1252.31`, and `1568.27`

## Wrapping Up

- A `while` loop repeats its body **as long as** its condition is `True`
- Every loop needs a **termination condition** and an update that moves toward it, just as recursion needs a base case
- For input validation, loop while the answer is **bad**, and ask again inside the loop
- Test your programs with wrong values too, not only with the ones you hope for

You now have all the tools for the last two parts of this module: one built on recursion, and one built on a loop.

**Next:** the module assignment, [The Sierpinski Triangle](4_Assignment_Sierpinski_Triangle.md)
