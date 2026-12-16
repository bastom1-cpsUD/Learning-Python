# Project: Basic Savings Calculator

## Overview

Time to put everything from this module together. You will write a program that asks the user for their name, their account balance, and their yearly interest rate, and then tells them how much money they'll have after **1 year**, **5 years**, and **10 years** if the interest compounds daily.

This project uses every skill from the module:

| Skill | Where it shows up |
|---|---|
| Scripting (Guide 2) | The whole project is a `.py` file run from the terminal |
| Variables and expressions (Guide 2) | Storing the inputs and evaluating the compound interest formula |
| Strings (Guide 2) | Building the header and the output lines |
| Input and output (Guide 3) | Asking for the name, balance, and rate, and printing the results |
| Functions (Guide 4) | Splitting the program into input, calculation, and output steps |

## Background: Compound Interest

When a bank pays you **interest**, it pays you a percentage of the money in your account. With **compound interest**, the interest you've earned gets added to your balance, and from then on *it* earns interest too. The more often interest is added (**compounded**), the faster your money grows.

With **daily compounding**, the bank adds a tiny bit of interest every day. The balance after $t$ years is:

$$A = P\left(1 + \frac{r}{365}\right)^{365t}$$

| Symbol | Meaning | Example |
|---|---|---|
| $A$ | The balance after $t$ years (what you're solving for) | |
| $P$ | The **principal**, the starting balance | `1000` |
| $r$ | The yearly interest rate **as a decimal** | 4.5% is `0.045` |
| $t$ | The number of years | `1`, `5`, or `10` |
| $365$ | The number of times interest is compounded per year (daily) | |

Reading the formula in plain English: each day, the balance is multiplied by $\left(1 + \frac{r}{365}\right)$, which is "one day's worth" of the yearly rate. Over $t$ years that happens $365t$ times.

> **Watch out:** people usually think about interest rates as percentages ("4.5%"), but the formula needs a decimal (`0.045`). Decide how your program will ask for the rate, and convert it if needed. The simplest approach is to ask for the percentage and divide by 100 in your code.

We are assuming the **principal does not change**: no deposits or withdrawals, only interest.

## Requirements

Your program must:

1. Ask the user for their **name**.
2. Ask the user for their current **balance**.
3. Ask the user for their yearly **interest rate**.
4. Calculate the balance after **1, 5, and 10 years** using the daily compounding formula.
5. Print the results in **exactly** this format:

    ```
    =====Savings Calculator====
    Hello, <name>. Your balance will be the following:
    after 1 years: <balance>
    after 5 years: <balance>
    after 10 years: <balance>
    ```

6. Display money with **2 decimal places** (Hint: `:.2f` from Guide 3).
7. Use **functions**. At minimum, write a function that calculates the future balance. It should take the principal, the rate, and the number of years as parameters, and **return** the new balance. Use the same function for all three time periods instead of writing the formula three times.

## Example Run

```
What is your name? Grace
What is your current balance? 1000
What is your yearly interest rate (in percent)? 4.5
=====Savings Calculator====
Hello, Grace. Your balance will be the following:
after 1 years: 1046.02
after 5 years: 1252.31
after 10 years: 1568.27
```

Use this example to check your math. If you enter the same values, you should get the same results.

## Suggested Approach

Remember: **think big first, then color in the details.**

1. **Plan the big steps.** Before writing any code, write the steps as comments in your file: get input, calculate three balances, print the report. A starting template with these steps is provided in [`templates/savings_calculator.py`](templates/savings_calculator.py).
2. **Write the calculation function first** and test it on its own. Call it with `1000`, `0.045`, and `1` and print the result. Does it give `1046.02...`?
3. **Add the input.** Remember that `input()` returns a string. Which conversion function do you need for a balance? For a rate?
4. **Add the output.** Get the header and the greeting printing correctly, then the three result lines.
5. **Test with several values,** including the example above, a rate of `0` (the balance should not change), and a large balance.

## Hints

- In Python, exponents are written with `**`, not `^`. (Remember Guide 1!)
- Watch your parentheses in the formula. Compare `(1 + r / 365) ** (365 * t)` with `1 + r / 365 ** 365 * t`. Only one of them is right. Why?
- The header line is `'=' * 5` + `'Savings Calculator'` + `'=' * 4`. Check that yours matches character for character.

## Extensions (optional)

Finished early? Try one of these:

- Also show how much **interest** was earned in each period (the new balance minus the starting balance).
- Ask the user for a custom number of years and show that one too.
- Write a second calculation function for **monthly** compounding ($n = 12$ instead of $365$) and compare the results with daily compounding. How big is the difference? Can you generalize your function so the number of compounding periods is a parameter?

## Submission Checklist

- [ ] The program runs with `python savings_calculator.py` and no errors
- [ ] It asks for a name, a balance, and an interest rate
- [ ] The output matches the required format exactly
- [ ] The example run above produces the same numbers
- [ ] The formula is written **once**, inside a function that is called three times
- [ ] The code has comments explaining each step
