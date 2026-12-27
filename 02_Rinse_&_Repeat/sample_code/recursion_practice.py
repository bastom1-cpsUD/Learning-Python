# recursion_practice.py
# Sample solution for Guide 2, Practice A: Writing Recursive Functions.


def count_up(n):
    """Print 1 up to n."""
    # Base case: n is 0 or less, so there is nothing to print.
    # Recursive case: count up to n - 1 first, THEN print n.
    if n > 0:
        count_up(n - 1)
        print(n)


def sum_to(n):
    """Return 1 + 2 + ... + n."""
    # Base case: the sum up to 0 is 0.
    # Recursive case: n plus the sum of everything below it.
    if n == 0:
        return 0
    else:
        return n + sum_to(n - 1)


def power(base, exponent):
    """Return base raised to exponent (0 or greater)."""
    # Base case: anything to the power of 0 is 1.
    # Recursive case: base times one smaller power.
    if exponent == 0:
        return 1
    else:
        return base * power(base, exponent - 1)


def count_digits(n):
    """Return how many digits a positive integer has."""
    # Base case: a number below 10 has one digit.
    # Recursive case: chop off the last digit, and count it as 1.
    if n < 10:
        return 1
    else:
        return 1 + count_digits(n // 10)


def climb(n):
    """Return how many ways there are to climb n stairs, 1 or 2 at a time."""
    # Base case: there is 1 way to climb 0 or 1 stairs.
    # Recursive case: the last move came from 1 stair below or 2 stairs below.
    # This is the Fibonacci sequence in disguise!
    if n <= 1:
        return 1
    else:
        return climb(n - 1) + climb(n - 2)


count_up(3)                                  # 1, 2, 3 on separate lines
print(sum_to(5))                             # 15
print(power(2, 10), power(5, 0))             # 1024 1
print(count_digits(4096), count_digits(7))   # 4 1
print(climb(3), climb(5))                    # 3 8
