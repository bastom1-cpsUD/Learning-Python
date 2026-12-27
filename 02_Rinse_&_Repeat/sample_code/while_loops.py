# while_loops.py
# Sample solution for Guide 3, Practice A: Printing Numbers.

# 1. Count up from 1 to 10
n = 1
while n <= 10:
    print(n)
    n = n + 1

# 2. Count down from 10 to 1
n = 10
while n > 0:
    print(n)
    n = n - 1
print('Liftoff!')

# 3. Even numbers from 2 to 20: start at 2 and go up by 2
n = 2
while n <= 20:
    print(n)
    n = n + 2

# 4. Running total of 1 to 100
n = 1
total = 0
while n <= 100:
    total = total + n
    n = n + 1
print('The total is', total)    # 5050

# 5. Let the user choose where to stop
stop = int(input('Count up to what number? '))
n = 1
while n <= stop:
    print(n)
    n = n + 1
# If the user enters 0, nothing is printed. The condition 1 <= 0 is False the
# very first time it is checked, so the body never runs.

# Question 1: with the update above the print, it prints 2 to 11. The 1 is
# changed before it is ever printed, and 10 becomes 11 before the last print.
#
# Question 2:
#   Loop A stops: 1, 2, 4, 8, 16, 32, 64, 128, and 128 < 100 is False.
#   Loop B never stops: 0 * 2 is still 0. There is an update, but it does not
#       get any closer to the end.
#   Loop C never stops: x starts above 0 and moves up, away from the end.
