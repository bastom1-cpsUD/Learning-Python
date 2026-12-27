# Assignment: The Sierpinski Triangle

## Overview

So far, your recursive functions have returned numbers or printed text. In this assignment, you'll use recursion to draw a picture:

![Sierpinski triangles at depths 0, 1, 2, and 3](images/sierpinski_depths.png)

This is the **Sierpinski triangle**. Start with a filled triangle, connect the midpoints of its three sides, and remove the middle. That leaves three smaller triangles in the corners. Then do the same thing to each of *those*, and so on.

Look at the depth 2 picture. Each of its three corners is a complete copy of the depth 1 picture. When a problem is made of smaller copies of itself, think recursion.

This assignment uses:

| Skill | Where it shows up |
|---|---|
| Variables and expressions (Module 1) | Calculating the midpoints |
| Functions and return values (Module 1) | Passing corners in, and getting a count back |
| Conditionals (Guide 1) | Deciding whether to stop |
| Recursion (Guide 2) | Splitting one triangle into three smaller ones |

## You Only Write the Logic

The starter file, [`templates/sierpinski_triangle.py`](templates/sierpinski_triangle.py), opens a window with a drawing and a slider. Copy it into your own folder and open it. It has two parts:

- **Part 1: The Logic.** One unfinished function, `draw_sierpinski`. **This is the only thing you change.**
- **Part 2: The Window.** The code that creates the window, the slider, and the shapes. It's already finished.

**You do not need to understand Part 2.** It uses tools we haven't covered, and that's fine. Programmers use code they haven't read all the time. You've never seen the code inside `print`, but you know what to give it and what it does. That's all you need here, too.

There is only one function from Part 2 that you will call yourself:

```python
paint_white_triangle(canvas, x1, y1, x2, y2, x3, y3)
```

Give it the `canvas` and three corners, and it paints a white triangle there. The `canvas` is the drawing area. You just pass it along.

### Try it first

Run the starter file before you change anything:

```bash
python sierpinski_triangle.py
```

You should see one solid blue triangle and the text `Blue triangles: 0`. Moving the slider doesn't change the picture yet. That's your job.

> **`No module named 'tkinter'`?** `tkinter` is the window toolkit that comes with Python, but some installations leave it out. On Ubuntu or Debian, run `sudo apt install python3-tk`. On a Mac with Homebrew, run `brew install python-tk`. The installers from [python.org](https://www.python.org/downloads/) for Windows and macOS already include it.

## How It Works

### One call handles one triangle

Each call to `draw_sierpinski` is responsible for a single triangle, described by its three corners:

```
                    (x1, y1)
                       /\
                      /  \
                     / top \
                    /        \
             mid12 /__________\ mid31
                  /\          /\
                 /  \ removed/  \
                /    \      /    \
               / bottom\   /bottom \
              /   left  \ /  right  \
             /___________V___________\
      (x2, y2)         mid23         (x3, y3)
```

It splits its own triangle once, then hands the three corner triangles to three more calls. It never worries about what they do with them. That's the leap of faith from Guide 2.

### The trick: erase what goes

You might expect to draw three small blue triangles at every step. There's an easier way. The big triangle is painted blue **once**, before your function is ever called. So the corners are *already* blue, and all you have to do is paint the **middle** white.

### Base case

`max_depth` comes from the slider. `current_depth` starts at 0 and goes up by one with every level of recursion. When they are equal, stop splitting: leave the triangle as it is and **return 1**, because it counts as one blue triangle.

### Recursive case

1. **Find the midpoints.** The midpoint of two points is the average of their x values and the average of their y values:

    $$\text{mid12} = \left(\frac{x_1 + x_2}{2},\ \frac{y_1 + y_2}{2}\right)$$

2. **Remove the middle** by painting a white triangle through the three midpoints.
3. **Recurse** on the top, bottom-left, and bottom-right triangles, with a `current_depth` that is one higher.
4. **Return the total:** the sum of what the three calls returned.

## Requirements

1. Complete `draw_sierpinski` in Part 1. Don't change Part 2.
2. The function must be **recursive**, with a clear base case. No loops.
3. The picture must be correct at every depth on the slider, from 0 to 7.
4. The function must **return** the number of blue triangles. The window shows it for you, and it should match this table:

    | Depth | 0 | 1 | 2 | 3 | 4 | 5 |
    |---|---|---|---|---|---|---|
    | Blue triangles | 1 | 3 | 9 | 27 | 81 | 243 |

## Suggested Approach

Work in small steps, and run the program after each one.

1. **On paper first.** Draw a large triangle and label its corners 1, 2, and 3. Mark the midpoints. For each of the three corner triangles, write down which point is its **top**, which is its **bottom-left**, and which is its **bottom-right**. This is the most important step of the assignment.
2. **Write the base case** (TODO 1). Run it. At depth 0, the label should now say 1.
3. **Find the midpoints and paint the middle** (TODOs 2 and 3). Run it and move the slider to 1. You should see one white triangle in the middle. The count will still be wrong.
4. **Add only the `top` recursive call** (part of TODO 4). Set the slider to 3. The white triangles should shrink toward the top corner.
5. **Add the other two calls** and return the total (TODOs 4 and 5). Check the picture and the counts.

## Hints

- **The order of the corners matters.** The function expects top, then bottom-left, then bottom-right. For the *top* triangle, the top corner is still `(x1, y1)`, its bottom-left is `mid12`, and its bottom-right is `mid31`.
- **On a computer screen, `y` gets bigger as you go *down*.** Your midpoint math works either way, but it helps if you print the coordinates while debugging.
- **Seeing a `RecursionError`?** Ask the two questions from Guide 2. Is there a base case? Does every call get closer to it? Check that you pass `current_depth + 1`, and not `current_depth`.
- **Seeing a `TypeError` about `NoneType`?** One of your paths ends without a `return`.

## Questions to Answer

Write your answers as comments at the top of your file.

1. Why does each extra level multiply the number of blue triangles by 3? Write a formula for the number of blue triangles at depth $d$.
2. How many blue triangles would there be at depth 10? Why do you think the slider stops at 7?
3. At depth 2, how many times is `draw_sierpinski` called in total? How many of those calls are base cases? (Hint: draw the call tree.)
4. Which triangle is finished first: the top, the bottom-left, or the bottom-right? How do you know?

## Extensions (optional)

- Paint the middle triangle only when `current_depth` is even. What do you get?
- Remove one of the three recursive calls. Predict the picture before you run it.
- Curious about Part 2? Find the color and change it. Then look for the line that connects the slider to your function.

## Submission Checklist

- [ ] The program runs with `python sierpinski_triangle.py` and no errors
- [ ] Only Part 1 was changed
- [ ] The function has a base case and three recursive calls
- [ ] The picture looks right at every depth from 0 to 7
- [ ] The number of blue triangles matches the table
- [ ] The questions are answered in comments

**Next:** the module project, [Square Root Approximation](5_Project_Square_Root.md)
