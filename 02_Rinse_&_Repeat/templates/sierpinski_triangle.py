# sierpinski_triangle.py
# Module 2 Assignment: The Sierpinski Triangle
#
# Name:
# Date:
#
# Draws a Sierpinski triangle in a window. A slider sets the depth, which is
# how many times the triangles are split.
#
# YOUR JOB: complete draw_sierpinski in PART 1. That is the only function you
# need to change.
#
# PART 2 creates the window, the slider, and the shapes. You do NOT need to
# read it, understand it, or change it.

import tkinter

# ============================================================================
# PART 1: THE LOGIC (your code goes here)
# ============================================================================


def draw_sierpinski(canvas, x1, y1, x2, y2, x3, y3, current_depth, max_depth):
    """Draw a Sierpinski triangle and return how many blue triangles it has.

    (x1, y1)        the top corner of this triangle
    (x2, y2)        the bottom-left corner
    (x3, y3)        the bottom-right corner
    current_depth   how many times we have split so far (starts at 0)
    max_depth       when to stop splitting (comes from the slider)

    canvas is the drawing area. You never use it yourself. Just pass it along
    to paint_white_triangle and to your recursive calls.

    The triangle is ALREADY blue when this function is called.
    """
    # TODO 1 (base case): if current_depth has reached max_depth, there is
    #        nothing left to split. This is one blue triangle, so return 1.

    # TODO 2: find the midpoint of each side. You need six values:
    #             mid12_x, mid12_y    between corners 1 and 2
    #             mid23_x, mid23_y    between corners 2 and 3
    #             mid31_x, mid31_y    between corners 3 and 1

    # TODO 3: remove the middle by calling paint_white_triangle with the canvas
    #         and the three midpoints:
    #             paint_white_triangle(canvas, x1, y1, x2, y2, x3, y3)

    # TODO 4 (recursive case): call draw_sierpinski once for each of the three
    #        corner triangles, with a current_depth that is one higher. Store
    #        what they return in top, bottom_left, and bottom_right.

    # TODO 5: return the total number of blue triangles. Replace the line below.
    return 0


# ============================================================================
# PART 2: THE WINDOW (you do not need to read or change anything below)
# ============================================================================

BLUE = '#1e64dc'
MAX_SLIDER_DEPTH = 7

# The corners of the big triangle
TOP_X, TOP_Y = 350, 30
LEFT_X, LEFT_Y = 50, 550
RIGHT_X, RIGHT_Y = 650, 550


def paint_white_triangle(canvas, x1, y1, x2, y2, x3, y3):
    """Paint a white triangle with a black outline."""
    canvas.create_polygon(x1, y1, x2, y2, x3, y3, fill='white', outline='black')


def main():
    """Create the window and redraw the triangle when the slider moves."""
    window = tkinter.Tk()
    window.title('Sierpinski Triangle')

    canvas = tkinter.Canvas(window, width=700, height=580, background='white')
    canvas.pack()
    label = tkinter.Label(window, font=('Arial', 16))
    label.pack()

    def redraw(slider_value):
        max_depth = int(slider_value)
        canvas.delete('all')
        canvas.create_polygon(TOP_X, TOP_Y, LEFT_X, LEFT_Y, RIGHT_X, RIGHT_Y,
                              fill=BLUE, outline='black')
        count = draw_sierpinski(canvas, TOP_X, TOP_Y, LEFT_X, LEFT_Y,
                                RIGHT_X, RIGHT_Y, 0, max_depth)
        label.config(text=f'Depth: {max_depth}     Blue triangles: {count}')

    slider = tkinter.Scale(window, from_=0, to=MAX_SLIDER_DEPTH, length=400,
                           orient='horizontal', label='Depth', command=redraw)
    slider.pack(pady=10)

    redraw(0)
    window.mainloop()


if __name__ == '__main__':
    main()
