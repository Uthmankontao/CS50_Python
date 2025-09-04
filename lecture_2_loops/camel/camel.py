# let's implement a program that prompts the user for the name of a variable in camel case and outputs
# the corresponding name in snake case. Assume that the user’s input will indeed be in camel case.

def main():
    camelCase = input("camelCase: ")
    snake_case(camelCase)


def snake_case(camel):
    for c in camel:
        if c.isupper():
            camel = camel.replace(c, "_" + c.lower())
        else:
            continue
    print("snake_case:", camel)

main()