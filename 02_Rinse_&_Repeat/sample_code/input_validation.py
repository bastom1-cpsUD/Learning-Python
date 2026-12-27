# input_validation.py
# Sample solution for Guide 3, Practice B: Checking Input.


def is_number(text):
    """Return True if text looks like a number that is 0 or greater."""
    return text.replace('.', '', 1).isdecimal()


def ask_positive():
    """Ask until the user enters a number greater than 0, then return it.

    This is the upgraded version from problem 5. The first version, from
    problem 1, crashes if the user types something like "hello":

        number = float(input('Enter a positive number: '))
        while number <= 0:
            print('The number has to be greater than 0. Try again.')
            number = float(input('Enter a positive number: '))
        return number
    """
    text = input('Enter a positive number: ')
    # is_number has to come first. If it fails, Python skips float(text).
    while not is_number(text) or float(text) == 0:
        print('Please enter a number greater than 0, such as 12 or 3.5.')
        text = input('Enter a positive number: ')
    return float(text)


def ask_yes_no(question):
    """Ask until the user types yes or no, then return the answer."""
    answer = input(question)
    # The answer is bad when it is not yes AND it is not no. With "or", every
    # answer would be bad, because nothing can be both words at once.
    while answer != 'yes' and answer != 'no':
        print('Please type yes or no.')
        answer = input(question)
    return answer


def quiz():
    """Repeat a question until it is answered correctly."""
    attempts = 1
    answer = input('What is 7 times 8? ')
    while answer != '56':
        print('Not quite. Try again.')
        answer = input('What is 7 times 8? ')
        attempts = attempts + 1
    print(f'Correct! Number of attempts: {attempts}')


def quiz_three_strikes():
    """Same quiz, but stop after 3 attempts."""
    attempts = 1
    answer = input('What is 7 times 8? ')
    # Keep going only while the answer is wrong AND there are attempts left
    while answer != '56' and attempts < 3:
        print('Not quite. Try again.')
        answer = input('What is 7 times 8? ')
        attempts = attempts + 1

    # The loop had two reasons to stop, so check which one it was
    if answer == '56':
        print(f'Correct! Number of attempts: {attempts}')
    else:
        print('Out of attempts. The answer is 56.')


number = ask_positive()
print(f'You entered {number}.')

if ask_yes_no('Do you want to take a quiz? ') == 'yes':
    quiz()

if ask_yes_no('Do you want to try it with only 3 attempts? ') == 'yes':
    quiz_three_strikes()
