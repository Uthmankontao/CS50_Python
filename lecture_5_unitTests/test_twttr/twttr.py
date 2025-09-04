import sys

def main():
    user_input = input("Input: ")
    print(f"Output: {shorten(user_input)}")


def shorten(word):
    voyelles = ["a", "e", "i", "o", "u"]

    for i in word:
        if (i.lower() or i.upper()) in voyelles:
            word = word.replace(i, "")
        else:
            continue
    return word

if __name__ == "__main__":
    main()
    