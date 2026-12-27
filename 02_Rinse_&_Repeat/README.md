# Module 2 - Rinse & Repeat: Recursion, Valued Functions, and Iteration

In this module, you will learn intermediate topics of programming in Python. First, you will be presented with boolean expressions and the conditional execution of code. Then, you will learn more about an alternative problem-solving tactic: recursion. Finally, you will further explore iterative algorithms and abstraction with the `while` loop.

## Learning Outcomes

After completing this module, you should be able to:

- Create boolean expressions to fit a programming problem
    - Describe what boolean inputs are required to trigger conditional execution of code
    - Utilize logical operators such as `and`, `or`, and `not`
    - Define cases to solve a certain problem

- Define recursive solutions for basic problems
    - Define a base case and recursive case for naturally recursive problems
    - Trace a recursive function by hand
    - Explore recursion through the Sierpinski Triangle assignment

- Utilize the `while` statement to handle repetitive tasks
    - Identify situations in which a `while` statement will be useful
    - Identify the termination condition needed to escape the loop and prevent an infinite loop
    - Verify user input, and repeat a question until the answer is valid
    - Compare floating-point numbers safely with an epsilon value

## Roadmap

Work through the steps below in order. Each reading sets up the guide that follows it, so finish the reading before opening the guide. Check off each box as you go.

### Part 1: Conditionals

- [ ] **Read** Think Python, Chapter 5: *Conditionals and Recursion* (the whole chapter)
- [ ] **Guide:** [Conditionals](1_Conditionals.md)
    - Use `if`, `elif`, and `else` to handle simple problems
    - First example: build a simple grade calculator
    - Practice A: solve simple problems with conditionals
    - Practice B: work out when a task calls for `and`, `or`, or `not`

### Part 2: Recursion

- [ ] **Review** Think Python, Chapter 5, from *Recursion* through *Infinite Recursion*
- [ ] **Read** Think Python, Chapter 6: *Fruitful Functions* (the whole chapter)
- [ ] **Guide:** [Recursion](2_Recursion.md)
    - Identify the base case and the recursive case
    - Work through factorial, the call stack, and the Fibonacci sequence
    - Practice A: write your own recursive functions
    - Practice B: trace recursive calls by hand

### Part 3: While Loops

- [ ] **Read** Think Python, Chapter 7: *Iteration* (the whole chapter)
- [ ] **Guide:** [While Loops](3_While_Loops.md)
    - See how a loop can run forever, and why its termination condition matters as much as a base case does in recursion
    - Practice A: print out numbers with a `while` loop
    - Practice B: verify input, and repeat a question until the answer is right
- [ ] **Revisit** your [Basic Savings Calculator](../01_The_Fundamentals/5_Project_Savings_Calculator.md) from Module 1 (Practice C in the While Loops guide)
    - Run it and enter wrong values on purpose to see what happens
    - Add input verification to **your own** copy of the project
    - Test it again with the same wrong values to see how it handles them now

### Part 4: Assignment

- [ ] **Assignment:** [Sierpinski Triangle](4_Assignment_Sierpinski_Triangle.md)
    - Write the recursive logic that draws the triangle
    - Start from the template in [`templates/sierpinski_triangle.py`](templates/sierpinski_triangle.py)
    - The window and drawing (GUI) code is already written. You do not need to understand it, only to fill in the logic

### Part 5: Project

- [ ] **Project:** [Square Root Approximation](5_Project_Square_Root.md)
    - Approximate square roots with Newton's method
    - Learn why rounding makes `==` unsafe for floating-point numbers
    - Choose an epsilon value to decide when two floating-point numbers are close enough to be equal
    - Start from the template in [`templates/square_root.py`](templates/square_root.py)

## Module Contents

| File | What it is |
| --- | --- |
| `README.md` | This roadmap |
| `1_Conditionals.md` | Guide 1: boolean expressions, `if`/`elif`/`else`, and logical operators |
| `2_Recursion.md` | Guide 2: base cases, recursive cases, and tracing |
| `3_While_Loops.md` | Guide 3: `while` loops, termination, and input verification |
| `4_Assignment_Sierpinski_Triangle.md` | Assignment instructions |
| `5_Project_Square_Root.md` | Project instructions |
| `images/` | Picture used in the assignment |
| `sample_code/` | Finished examples that go with the guides |
| `templates/` | Starter code for the assignment and the project |
