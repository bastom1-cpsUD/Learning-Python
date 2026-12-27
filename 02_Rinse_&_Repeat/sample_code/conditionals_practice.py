# conditionals_practice.py
# Sample solution for Guide 1, Practice A and Practice B.
# (Practice A, problem 5 is at the bottom of grade_calculator.py.)

# ----- Practice A: Simple Conditionals -----


def even_or_odd(number):
    """Return 'even' or 'odd'."""
    if number % 2 == 0:
        return 'even'
    else:
        return 'odd'


def pass_or_fail(score):
    """Return 'pass' for a score of 60 or higher, and 'fail' otherwise."""
    if score >= 60:
        return 'pass'
    else:
        return 'fail'


def water_state(celsius):
    """Return the state of water. The boundaries are 0 and 100."""
    if celsius <= 0:
        return 'solid'
    elif celsius >= 100:
        return 'gas'
    else:
        return 'liquid'


def larger(a, b):
    """Return the larger number. If they are equal, either one is correct."""
    if a > b:
        return a
    else:
        return b


print(even_or_odd(4), even_or_odd(7))                          # even odd
print(pass_or_fail(60), pass_or_fail(59.9))                    # pass fail
print(water_state(0), water_state(25), water_state(100))       # solid liquid gas
print(larger(3, 8), larger(8, 3), larger(5, 5))                # 8 8 5

# ----- Practice B: More Than One Condition -----


def earns_credit(score, attendance):
    """Both requirements must be met, so this needs "and"."""
    return score >= 70 and attendance >= 80


def free_shipping(total, is_member):
    """Either reason is enough, so this needs "or"."""
    return total >= 50 or is_member


def freezer_alarm(temperature):
    """The alarm goes off OUTSIDE the range, so this needs "or"."""
    return temperature < -90 or temperature > -70


def can_use_lab(has_training, is_daytime, has_supervisor):
    """Training is always required, plus at least one of the other two."""
    return has_training and (is_daytime or has_supervisor)


def is_weekday(day):
    """A weekday is any day that is not on the weekend."""
    return not (day == 'Saturday' or day == 'Sunday')
    # This means the same thing:
    #     return day != 'Saturday' and day != 'Sunday'


def is_leap_year(year):
    """Divisible by 4 but not by 100, unless it is also divisible by 400."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


print(earns_credit(75, 90), earns_credit(75, 50))              # True False
print(free_shipping(20, True), free_shipping(20, False))       # True False
print(freezer_alarm(-80), freezer_alarm(-60))                  # False True
print(can_use_lab(True, False, True))                          # True
print(can_use_lab(False, True, True))                          # False
print(is_weekday('Monday'), is_weekday('Sunday'))              # True False
print(is_leap_year(2024), is_leap_year(2023))                  # True False
print(is_leap_year(1900), is_leap_year(2000))                  # False True

# Question 1: with "and", the freezer alarm would never go off, because no
# temperature is both below -90 and above -70.
#
# Question 2: without parentheses, Python reads the rule as
#     (has_training and is_daytime) or has_supervisor
# so an untrained person with a supervisor would be let in:
# can_use_lab(False, False, True) would be True.
