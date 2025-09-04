# let's  implement a program that prompts the user for a str of text and then outputs that same text but with
# all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.

def main():
    text = input('Input: ')
    print(shorten(text))


def shorten(user_input):
    voyels = ["a", "e", "i", "o", 'u']
    for c in user_input:
        if c.lower() in voyels or c.upper() in voyels:
            user_input = user_input.replace(c, '')
        else:
            continue
    return user_input


main()