# variables.py
# Sample solution for Guide 2, Practice A: Variables and Equations.

# 1. Rectangle
length = 8
width = 3
area = length * width
perimeter = 2 * (length + width)
print('The area is', area)
print('The perimeter is', perimeter)

# 2. Temperature conversion: C = 5/9 * (F - 32)
fahrenheit = 98.6
celsius = 5 / 9 * (fahrenheit - 32)
print(fahrenheit, 'degrees Fahrenheit is', celsius, 'degrees Celsius')

# 3. Reassignment: the right side is evaluated first, then the name is updated
count = 10
count = count + 5    # 15
count = count * 2    # 30
count = count - 3    # 27
print('The final count is', count)

# 4. Order of operations
a = 4
b = 2
print(a + b * 2)     # 8: multiplication happens before addition
print((a + b) * 2)   # 12: parentheses force the addition to happen first
