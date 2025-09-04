# let's implement a program that prompts the user for a vanity plate and then output Valid if meets all
# of the requirements or Invalid if it does not. Assume that any letters in the user’s input will be uppercase.
# Structure your program per the below, wherein is_valid returns True if s meets all requirements and False
# if it does not. Assume that s will be a str. You’re welcome to implement additional functions for is_valid
# to call (e.g., one function per requirement).


def main():
    plate = input("plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    liste = is_zero(s)
    if (2 <= len(s) <= 6 and s[:2].isalpha()) and (s[-1].isnumeric() or s[:].isalpha()) and (not liste or liste[0] != 0) and (is_ponctuation(s)):
        return True
    else:
        return False


def is_ponctuation(s):
    for i in [" ", ",", "."]:
        if i in s:
            return False
    return True

           
def is_zero(s):
    liste = []
    for i in s:
        if i.isnumeric():
            liste.append(int(i))
        else:
            continue
    return liste



main()