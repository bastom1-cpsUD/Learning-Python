# function_chain.py
# Sample solution for Guide 4, Practice: The Function Chain.
# Each function does exactly one job: get input, calculate, or print.


def display_area(length, width, area):
    """Print the result. This function only prints (a void function)."""
    print(f'A {length} by {width} rectangle has an area of {area:.2f}')


def calculate_area(length, width):
    """Return the area of a rectangle. This function only calculates."""
    area = length * width
    return area
    # Question 1: a print(area) here would never run, because return
    # exits the function immediately.


def rectangle_report():
    """Start the chain: get input, then pass it along to the other functions."""
    length = float(input('Enter the length: '))
    width = float(input('Enter the width: '))
    area = calculate_area(length, width)
    display_area(length, width, area)


rectangle_report()
rectangle_report()
rectangle_report()

# Question 2: print(length) here raises a NameError. length was a local
# variable of rectangle_report, and it was destroyed when that function ended.
#
# Question 3: keeping input, calculation, and output separate means
# calculate_area can be reused anywhere, no matter where the numbers come from.
#
# Question 4: there are three frames while calculate_area runs:
#     __main__          (no variables of its own in this script)
#     rectangle_report  length, width  (its area doesn't exist yet)
#     calculate_area    length, width, area
