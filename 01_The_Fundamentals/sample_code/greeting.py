# greeting.py
# Sample solution for Guide 3, Practice: Greeting Program.

# Input: input() always returns a string, so the age is converted with int()
name = input('What is your name? ')
age = int(input('How old are you? '))

# Output
print(f'Hello {name}, you are {age} years old.')

# Extensions
print(f'In 10 years, you will be {age + 10} years old.')
print(f'You are roughly {age * 365} days old.')
