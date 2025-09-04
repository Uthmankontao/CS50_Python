# let's implement a program that prompts the user for a str in English and then outputs the “emojized” version of that 
# str, converting any codes (or aliases) therein to their corresponding emoji.
from emoji import emojize

def main():
    user_input = input("Input: ")
    my_emoji(user_input)


def my_emoji(prompt):
    print("Output:", emojize(prompt))

if __name__ == "__main__":
    main()