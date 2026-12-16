# Module 1: The Fundamentals

Variables, Expressions, and Functions

## Introduction

Every program, no matter how large, is built from a handful of small ideas: values, the names we give them, the operations we perform on them, and the functions we wrap them in. This module introduces those ideas one at a time. You will start by talking to Python directly through the interpreter, move on to writing scripts that live in their own files, learn how a program talks with its user through input and output, and finally learn how functions let you write a piece of logic once and use it as many times as you need. The module ends with a small but complete program: a savings calculator that brings all of these pieces together.

## Learning Outcomes

By the end of this module, you should be able to:

- Check your Python version and use the interactive interpreter for quick calculations
- Explain the difference between running code line by line in the interpreter and running a script
- Navigate to a folder in the terminal and run a script with `python filename.py`
- Assign values to variables and use them in arithmetic expressions
- Combine and repeat strings with `+` and `*`
- Read text and numbers from the user with `input()`, and display results with `print()`
- Define and call functions that take parameters and return values
- Explain why variables created inside a function only exist while that function runs

## Roadmap

Work through the steps below in order. Each reading sets up the guide that follows it, so finish the reading before opening the guide. Check off each box as you go.

### Part 1: The Way of the Program

- [ ] **Read** Think Python, Chapter 1: *The Way of the Program*
- [ ] **Guide:** [Hello World and the Interpreter](1_Hello_World_Interpreter.md)
    - Check your Python version and start the interpreter
    - Run your first `print("Hello, World!")`
    - Use the interpreter as a calculator (`+`, `-`, `*`, `/`, `**`)

### Part 2: Variables, Expressions, and Statements

- [ ] **Read** Think Python, Chapter 2: *Variables, Expressions and Statements*
- [ ] **Guide:** [Variables and Scripting](2_Variables_and_Scripting.md)
    - Warm-up: navigate the terminal with `ls`, `cd`, and `..`
    - Write a script in its own file and run it with `python filename.py`
    - Practice A: assign variables, write equations with them, and print the results
    - Practice B: build and repeat strings with `+` and `*`
- [ ] **Guide:** [Input and Output](3_Input_and_Output.md) (continues the Chapter 2 material, no new reading)
    - Read a string and an integer from the user
    - Practice: write a program that prints "Hello *name*, you are *age* years old."

### Part 3: Functions

- [ ] **Read** Think Python, Chapter 3: *Functions*, Sections 3.1 to 3.8 (stop before 3.9, *Stack Diagrams*)
- [ ] **Guide:** [Functions](4_Functions.md)
    - See how functions remove repeated code
    - Practice: build a function chain (prompt for input, then calculate, then print)
    - Explore how variables inside a function are temporary

### Part 4: Mini Project

- [ ] **Project:** [Basic Savings Calculator](5_Project_Savings_Calculator.md)
    - Ask for a name, an account balance, and an interest rate
    - Use daily compounding to find the balance after 1, 5, and 10 years
    - Start from the template in [`templates/savings_calculator.py`](templates/savings_calculator.py)

## Module Contents

| File | What it is |
| --- | --- |
| `README.md` | This roadmap |
| `1_Hello_World_Interpreter.md` | Guide 1: the interpreter, Hello World, and calculations |
| `2_Variables_and_Scripting.md` | Guide 2: terminal navigation, scripts, variables, and strings |
| `3_Input_and_Output.md` | Guide 3: `input()` and `print()` |
| `4_Functions.md` | Guide 4: defining functions, scope, and the function chain |
| `5_Project_Savings_Calculator.md` | Mini project instructions |
| `sample_code/` | Finished examples that go with the guides |
| `templates/` | Starter code for the mini project |
