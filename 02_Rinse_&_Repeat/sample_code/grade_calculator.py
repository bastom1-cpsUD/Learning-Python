# grade_calculator.py
# Finished exhibit from Guide 1: A Simple Grade Calculator.


def letter_grade(score):
    """Return the letter grade for a score from 0 to 100."""
    # The strictest condition comes first. Each elif is only reached when
    # every condition above it was False.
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


score = float(input('Enter your score (0-100): '))

# Either problem alone makes the score invalid, so this needs "or"
if score < 0 or score > 100:
    print('That is not a valid score.')
else:
    print(f'Your grade is {letter_grade(score)}.')

# Practice A, problem 5: the A+ branch has to go ABOVE the A branch:
#
#     if score >= 97:
#         return 'A+'
#     elif score >= 90:
#         return 'A'
#
# If it went below, a 98 would match score >= 90 first and never reach it.
