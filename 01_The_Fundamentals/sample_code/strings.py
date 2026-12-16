# strings.py
# Sample solution for Guide 2, Practice B: String Manipulation.

# 1. Concatenation with a space in the middle
first_name = 'Ada'
last_name = 'Lovelace'
full_name = first_name + ' ' + last_name
print(full_name)

# 2. Greeting
greeting = 'Hello, '
print(greeting + full_name + '!')

# 3. A banner made with string repetition
border = '=' * 30
print(border)
print(full_name)
print(border)

# 4. Repetition
laugh = 'ha'
print(laugh * 5)

# 5. Numbers must be converted to strings before using +
year = 2025
print('The year is ' + str(year))

# 6. Challenge: * happens before +, just like with numbers
print('ab' * 3 + 'c')      # abababc
print(('ab' + 'c') * 3)    # abcabcabc
