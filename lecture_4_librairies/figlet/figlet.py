# let's  implement a program that:
    # Expects zero or two command-line arguments:
        # Zero if the user would like to output text in a random font.
        # Two if the user would like to output text in a specific font, in which case the first of the two should 
        # be -f or --font, and the second of the two should be the name of the font.
    # Prompts the user for a str of text.
    # Outputs that text in the desired font.

from pyfiglet import Figlet
import sys
import random

def main():

    if len(sys.argv) == 1:
        get_random_figlet()
    elif len(sys.argv) == 3:
        get_figlet()
    else:
        sys.exit("Invalid usage")


def get_figlet():
    figlet = Figlet()
    liste_fonts = figlet.getFonts()
    if (sys.argv[1] in ["-f", "--font"]) and (sys.argv[2] in liste_fonts):
        user__input = input("Input: ")
        figlet.setFont(font = sys.argv[2])
        print(f"Output:\n {figlet.renderText(user__input)}")
    else:
         sys.exit("Invalid usage")

    
        
def get_random_figlet():
    figlet = Figlet()
    liste_fonts = figlet.getFonts()
    user__input = input("Input: ")
    name_font = random.choice(liste_fonts)
    figlet.setFont(font = name_font)
    print(f"Output:\n {figlet.renderText(user__input)}")


if __name__ ==  "__main__":
    main()