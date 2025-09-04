# let's  implement a program that:
# Prompts the user for a level, n. If the user does not input a positive integer, the program should prompt again.
# Randomly generates an integer between 1 and n, inclusive, using the random module.
# Prompts the user to guess that integer. If the guess is not a positive integer, the program should prompt the user again.
    # If the guess is smaller than that integer, the program should output Too small! and prompt the user again.
    # If the guess is larger than that integer, the program should output Too large! and prompt the user again.
    # If the guess is the same as that integer, the program should output Just right! and exit.

import random

def main():
    
    level = get_level()
    guess(level)

def get_level():
    while True:
        try:
            level = int(input("Level: "))
        except ValueError:
            continue
        if level >= 1:
            break
    return level

def guess(level):
    value_to_guess = random.randint(1, level)
    while True:
        try:
            user_guess = int(input("Guess: "))
            if user_guess < 1:
                continue
        except ValueError:
            continue

        if user_guess == value_to_guess:
            print("Just right !")
            break
        elif user_guess > value_to_guess:
            print("Too large")
        else:
            print("Too small")

main()