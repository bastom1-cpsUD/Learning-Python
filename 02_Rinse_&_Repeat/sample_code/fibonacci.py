# fibonacci.py
# Finished exhibit from Guide 2: Fibonacci.


def fibonacci(n):
    """Return the nth Fibonacci number. n must be an integer, 0 or greater."""
    if n == 0:                                       # base case 1
        return 0
    elif n == 1:                                     # base case 2
        return 1
    else:                                            # recursive case
        return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_trace(n, depth):
    """Same as fibonacci, but print each call and each return.

    depth is how deep we are in the call tree. It is only used to indent
    the output: 4 spaces for each level.
    """
    indent = ' ' * 4 * depth
    print(f'{indent}call f({n})')

    if n == 0:
        result = 0
    elif n == 1:
        result = 1
    else:
        left = fibonacci_trace(n - 1, depth + 1)
        right = fibonacci_trace(n - 2, depth + 1)
        result = left + right

    print(f'{indent}f({n}) returns {result}')
    return result


print('fibonacci(8) is', fibonacci(8))    # 21
print()
print('Every call made by fibonacci(4):')
fibonacci_trace(4, 0)
