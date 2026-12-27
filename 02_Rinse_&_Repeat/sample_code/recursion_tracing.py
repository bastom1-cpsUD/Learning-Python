# recursion_tracing.py
# Answers for Guide 2, Practice B: Tracing.
# Try each trace on paper before reading this file!


# ----- Trace 1 -----
def puzzle(n):
    if n == 0:
        return 0
    else:
        return n % 10 + puzzle(n // 10)


print('puzzle(352) =', puzzle(352))    # 10

# 1. puzzle(352), puzzle(35), puzzle(3), puzzle(0)
# 2. Four puzzle frames, with n = 352, 35, 3, and 0
# 3. It returns 2 + 5 + 3 + 0 = 10. The function adds up the digits of n:
#    n % 10 is the last digit, and n // 10 is everything except the last digit.


# ----- Trace 2 -----
def echo(n):
    if n > 0:
        print('down', n)
        echo(n - 1)
        print('up', n)


echo(3)

# 1. down 3, down 2, down 1, up 1, up 2, up 3
#    The "up" lines wait until the recursive call is finished, so they come
#    out in the opposite order.
# 2. The base case is n <= 0. The if is skipped, so the function does nothing
#    and returns.


# ----- Trace 3 -----
def mystery(n):
    if n <= 0:
        return 2
    elif n == 1:
        return 1
    else:
        return mystery(n - 4) + mystery(n // 2) + 1


print('mystery(12) =', mystery(12))    # 25

# Filling in the values bottom-up:
#
#   n <= 0        returns 2                        (base case)
#   mystery(1)    returns 1                        (base case)
#   mystery(2)  = mystery(-2) + mystery(1) + 1  =   2 + 1 + 1  =  4
#   mystery(3)  = mystery(-1) + mystery(1) + 1  =   2 + 1 + 1  =  4
#   mystery(4)  = mystery(0)  + mystery(2) + 1  =   2 + 4 + 1  =  7
#   mystery(6)  = mystery(2)  + mystery(3) + 1  =   4 + 4 + 1  =  9
#   mystery(8)  = mystery(4)  + mystery(4) + 1  =   7 + 7 + 1  = 15
#   mystery(12) = mystery(8)  + mystery(6) + 1  =  15 + 9 + 1  = 25
#
# Stretch: 19 calls in total, and 10 of them are base cases.


# ----- Trace 4 -----
# sum_evens(5) calls sum_evens(3), then 1, then -1, then -3... It jumps right
# over 0, never reaches the base case, and ends in a RecursionError.
# Changing the base case from n == 0 to n <= 0 catches every number:
def sum_evens(n):
    """Return 2 + 4 + ... + n, for an even number n."""
    if n <= 0:
        return 0
    else:
        return n + sum_evens(n - 2)


print('sum_evens(6) =', sum_evens(6))    # 12

# It always stops now, but sum_evens(5) returns 5 + 3 + 1 = 9, which is not a
# sum of evens. Stopping and being correct are two different things!
