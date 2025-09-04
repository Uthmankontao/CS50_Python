# let's implement a program  in Python that prompts the user for mass as an integer (in kilograms) and then outputs the 
# equivalent number of Joules as an integer. Assume that the user will input an integer.

def main():
    userInput = int(input('m: '))
    E = einstein(userInput)
    print(f"E: {E}")

def einstein(m, c=300000000):
    return m * pow(c, 2)

main()