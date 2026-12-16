# savings_calculator.py
# Module 1 Project: Basic Savings Calculator
#
# Name:
# Date:
#
# Asks the user for their name, balance, and yearly interest rate, then
# prints their balance after 1, 5, and 10 years with daily compounding:
#
#     A = P * (1 + r / 365) ** (365 * t)
#
#     P = starting balance (principal)
#     r = yearly interest rate as a DECIMAL (4.5% -> 0.045)
#     t = number of years


def future_balance(principal, rate, years):
    """Return the balance after `years` years of daily compounding.

    rate is a decimal, so 4.5% is passed in as 0.045.
    """
    # TODO: write the daily compounding formula and return the result
    pass


def print_report(name, one_year, five_years, ten_years):
    """Print the results in the required format."""
    # TODO: print the header, the greeting, and the three balances
    #       (2 decimal places each)
    pass


def savings_calculator():
    """Get input from the user, calculate the balances, and print the report."""
    # TODO: ask for the user's name

    # TODO: ask for the balance (which conversion function do you need?)

    # TODO: ask for the interest rate in percent, and convert it to a decimal

    # TODO: call future_balance three times: for 1, 5, and 10 years

    # TODO: call print_report with the results
    pass


savings_calculator()
