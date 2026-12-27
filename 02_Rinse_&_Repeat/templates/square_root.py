# square_root.py
# Module 2 Project: Square Root Approximation
#
# Name:
# Date:
#
# Asks the user for a number and approximates its square root with Newton's
# method. Each new guess is the average of the old guess and number / guess:
#
#     next_guess = (guess + number / guess) / 2
#
# The program stops when two guesses in a row are close enough to be
# considered equal.

import math    # only used in print_report, to check your answer

# TODO: choose how close two floats must be to count as equal.
#       Start with 0.0000001. (A value that never changes is a "constant", and
#       is written in capital letters by convention.)
EPSILON = None


def is_number(text):
    """Return True if text looks like a number that is 0 or greater."""
    return text.replace('.', '', 1).isdecimal()


def close_enough(a, b):
    """Return True if a and b are less than EPSILON apart."""
    # TODO: compare the distance between a and b to EPSILON
    pass


def improve_guess(number, guess):
    """Return a better guess for the square root of number."""
    # TODO: write Newton's formula and return the result
    pass


def square_root(number):
    """Return an approximate square root of number (0 or greater)."""
    # TODO: handle 0 as a special case (why does the formula fail for 0?)

    # TODO: make a first guess, and improve it once

    # TODO: while the last two guesses are NOT close enough, keep improving

    # TODO: return the final guess
    pass


def get_number():
    """Ask until the user enters a number that is 0 or greater. Return it."""
    # TODO: validate the input with a while loop, as in Guide 3
    pass


def print_report(number, root):
    """Print the approximation next to Python's own answer."""
    # TODO: print the results in the required format.
    #       math.sqrt(number) gives you Python's answer.
    pass


def square_root_calculator():
    """Get a number, approximate its square root, and print the report."""
    # TODO: call get_number, square_root, and print_report
    pass


square_root_calculator()
