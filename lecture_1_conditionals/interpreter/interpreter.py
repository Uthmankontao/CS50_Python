# let's implement a program that prompts the user for an arithmetic expression and then calculates and outputs 
# the result as a floating-point value formatted to one decimal place. Assume that the user's input will be 
# formatted as x y z, with one space between x and y and one space between y and z, 
# wherein: x is an integer, y is +, -, *, / and z is an integer


def main():
    expression = input('Expression: ')
    result = calculator(expression)
    print(result)


def calculator(operation):
    x, y, z = operation.split(" ")
    x, z = int(x), int(z)
    match y:
        case "+":
            return float(x + z)
        case "-":
            return float(x - z)
        case "*":
            return float(x * z)
        case "/":
            if z != 0:
                return float(x / z)
            else:
                return "impossible to divide by zero"
        case _:
            pass


main()