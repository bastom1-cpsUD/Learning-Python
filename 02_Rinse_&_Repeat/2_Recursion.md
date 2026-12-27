# Guide 2: Recursion

**Reading:** Think Python, Chapter 5 (reread *Recursion*, *Stack Diagrams for Recursive Functions*, and *Infinite Recursion*) and Chapter 6: Fruitful Functions

## What You Will Do

- Learn what **recursion** is and when a problem calls for it
- Identify the **base case** and the **recursive case** of a function
- Follow a recursive function on the **call stack**, and see what happens when the base case is missing
- **Exhibit:** solve the Fibonacci sequence recursively
- **Practice A:** write your own recursive functions
- **Practice B:** trace recursive functions by hand

## What Is Recursion?

Imagine you're standing in a long line and want to know how many people are ahead of you. You could count them all. Or you could tap the person in front of you and ask *them* the same question. They ask the person in front of them, and so on, until the question reaches the first person in line, who just says "zero." Then the answers come back: each person adds one to what they heard and passes it along.

Nobody solved the whole problem. Everyone solved a tiny piece and trusted the next person with a **smaller version of the same problem**. That is recursion.

> A function is **recursive** when it solves a problem by calling *itself* on a smaller version of that problem.

Every recursive function needs two parts:

1. **Base case:** the smallest version of the problem, which you can answer right away with no more calls. (The first person in line says "zero.")
2. **Recursive case:** the function calls itself on a smaller input, then uses that answer to build its own. ("Whatever they said, plus one.")

And one rule ties them together: **every recursive call must move closer to the base case.**

Notice that the function has to *decide* which case it's in. That's a conditional, and it's why this guide comes after Guide 1.

## A First Example: Factorial

The factorial of 4, written $4!$, is $4 \times 3 \times 2 \times 1 = 24$. Look closely and you'll see a smaller copy of the problem hiding inside: $4! = 4 \times 3!$. In general:

$$n! = \begin{cases} 1 & \text{if } n = 0 \\ n \times (n - 1)! & \text{if } n > 0 \end{cases}$$

The code is almost a direct translation:

```python
def factorial(n):
    if n == 0:                       # base case
        return 1
    else:
        return n * factorial(n - 1)  # recursive case

print(factorial(4))    # 24
```

## The Call Stack

How can `factorial` be running several times at once without the different values of `n` getting mixed up? Remember from Module 1 that each function *call* gets its own **frame**, with its own local variables. That is just as true when a function calls itself.

Python keeps the frames on the **call stack**. A call **pushes** a new frame onto the stack, and a `return` **pops** it off. Here is `factorial(3)`:

```
call factorial(3)
    call factorial(2)
        call factorial(1)
            call factorial(0)
            factorial(0) returns 1          <-- base case
        factorial(1) returns 1 * 1 = 1
    factorial(2) returns 2 * 1 = 2
factorial(3) returns 3 * 2 = 6
```

Read it as two trips:

- **On the way down**, no multiplying happens. Every call is paused at `n * factorial(n - 1)`, waiting for an answer.
- **On the way back up**, each call finally gets its answer, finishes its multiplication, and returns.

At the deepest point, all of these frames exist at the same time, each with its own `n`. As in the textbook, new frames go at the bottom:

```
__main__    |
factorial   |  n --> 3
factorial   |  n --> 2
factorial   |  n --> 1
factorial   |  n --> 0
```

### What if there's no base case?

Then nothing ever says stop. Try it:

```python
def forever(n):
    return n * forever(n - 1)

forever(3)
```

```
RecursionError: maximum recursion depth exceeded
```

Each unfinished call takes up memory, so Python gives up after about 1,000 frames. This is called **infinite recursion**, and in general, running out of stack space is called a **stack overflow**.

Having a base case isn't enough, either. You have to actually *reach* it. What does `factorial(-1)` do with our function above? It goes to `-2`, then `-3`, moving *away* from 0 forever. When you see a `RecursionError`, ask two questions:

1. Is there a base case?
2. Does every call get closer to it?

### The leap of faith

Following every call in your head gets exhausting. When *writing* a recursive function, do what the textbook calls a **leap of faith**: assume the recursive call already works. If `factorial(n - 1)` correctly gives you $(n-1)!$, does `n * factorial(n - 1)` give you $n!$? Yes. Is the base case right? Yes. Then you're done.

---

## Exhibit: Fibonacci

The **Fibonacci sequence** starts with 0 and 1, and every number after that is the sum of the two before it:

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| `fibonacci(n)` | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 |

### Step 1: Find the recursive case

"The sum of the two before it" is already a recursive description:

$$\text{fibonacci}(n) = \text{fibonacci}(n - 1) + \text{fibonacci}(n - 2)$$

### Step 2: Find the base case

Where does that rule stop working? `fibonacci(1)` would need `fibonacci(-1)`, which doesn't exist. And `fibonacci(0)` has nothing before it at all. We need **two** base cases, because the recursive case reaches back two steps.

### Step 3: Write it

```python
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
```

### Step 4: Trace it

Each call that isn't a base case makes *two* more calls, so instead of a straight line, we get a **call tree**. Here is `fibonacci(4)`, shortened to `f(4)`:

```
                      f(4) = 3
                 /                \
          f(3) = 2                 f(2) = 1
         /        \               /        \
    f(2) = 1     f(1) = 1    f(1) = 1     f(0) = 0
   /        \
f(1) = 1   f(0) = 0
```

Python doesn't build this all at once. It follows the left branch all the way to the bottom before starting on the right one.

Now look for repeats. `f(2)` is worked out twice, from scratch. Recursion doesn't remember answers it already found. For small numbers, who cares? But the repeats pile up quickly:

| Call | Total number of calls |
|---|---|
| `fibonacci(5)` | 15 |
| `fibonacci(10)` | 177 |
| `fibonacci(20)` | 21,891 |
| `fibonacci(30)` | 2,692,537 |

The recursive version is short and easy to read, but it isn't fast. That's a real tradeoff in computer science, and we'll meet it again.

The finished exhibit is in [`sample_code/fibonacci.py`](sample_code/fibonacci.py). It includes a second version that prints every call, so you can watch the tree above happen.

---

## Practice A: Writing Recursive Functions

Create a script called `recursion_practice.py`. **For each function, write the base case and the recursive case as comments before writing any code.** No loops.

1. **Count up.** The textbook's `countdown(n)` prints `n` down to 1. Write `count_up(n)` that prints 1 up to `n`. (Hint: you only need to move *one* line. What happens if you print *after* the recursive call instead of before it?)
2. **Sum to n.** Write `sum_to(n)` that returns $1 + 2 + \dots + n$. For example, `sum_to(5)` is `15`.
3. **Power.** Write `power(base, exponent)` that returns `base` raised to `exponent` without using `**`. Assume the exponent is 0 or greater. What is anything to the power of 0?
4. **Count the digits.** Write `count_digits(n)` that returns how many digits a positive integer has. For example, `count_digits(4096)` is `4`. (Hint: `4096 // 10` is `409`. What's the smallest number of digits a number can have?)
5. **Challenge: stairs.** You can climb stairs one or two steps at a time. Write `climb(n)` that returns how many different ways there are to climb `n` stairs. For example, `climb(3)` is `3`: (1, 1, 1), (1, 2), and (2, 1). (Hint: your last move was either one step or two. How many ways were there to get to where you made that move from?)

---

## Practice B: Tracing

Writing recursion takes faith. *Debugging* it takes tracing. Do these **on paper first**, then run the code to check yourself.

**How to trace:** work **top-down** to find out which calls happen, then **bottom-up** to fill in what each one returns. Write down each value once, so you never have to work out the same call twice.

### Trace 1: One call at a time

```python
def puzzle(n):
    if n == 0:
        return 0
    else:
        return n % 10 + puzzle(n // 10)

print(puzzle(352))
```

1. List every call in order, with its value of `n`.
2. Draw the stack diagram at its deepest point. How many `puzzle` frames are there?
3. What does `puzzle(352)` return? In plain English, what does this function do?

### Trace 2: Before or after?

```python
def echo(n):
    if n > 0:
        print('down', n)
        echo(n - 1)
        print('up', n)

echo(3)
```

1. Write the exact output, line by line.
2. This function has a base case, but it's hidden. What is it, and what does the function do there?

### Trace 3: A call tree

```python
def mystery(n):
    if n <= 0:
        return 2
    elif n == 1:
        return 1
    else:
        return mystery(n - 4) + mystery(n // 2) + 1

print(mystery(12))
```

1. Write `mystery(12)` at the top of your page. Every call that isn't a base case has two children: `mystery(n - 4)` on the left and `mystery(n // 2)` on the right. Keep drawing until every branch ends in a base case.
2. Work back up. Each node is left + right + 1. What does `mystery(12)` return?
3. **Stretch:** how many calls were made in total? How many were base cases?

> **Watch out:** `//` rounds down, so `3 // 2` is `1`.

### Trace 4: Find the bug

```python
def sum_evens(n):
    """Return 2 + 4 + ... + n, for an even number n."""
    if n == 0:
        return 0
    else:
        return n + sum_evens(n - 2)
```

`sum_evens(6)` correctly returns `12`. What happens with `sum_evens(5)`, and why? How would you change the base case so that it always stops?

---

When you're done, compare with [`sample_code/recursion_practice.py`](sample_code/recursion_practice.py) for Practice A and [`sample_code/recursion_tracing.py`](sample_code/recursion_tracing.py) for Practice B.

## Wrapping Up

- Recursion solves a problem by handing a **smaller copy of the same problem** to itself
- The **base case** stops it, and every call has to get closer to that base case
- Each call has its own frame: they pile up on the way down and finish on the way back up
- To *write* recursion, take the leap of faith. To *debug* it, trace it

Recursion is one way to repeat work. Next, you'll learn the other one, and see that it has its own version of the base case.

**Next:** Read Chapter 7 of Think Python, then continue to [Guide 3: While Loops](3_While_Loops.md).
