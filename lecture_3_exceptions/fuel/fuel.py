# let's implement a program that prompts the user for a fraction, formatted as X/Y, wherein each of X and Y is an
# integer, and then outputs, as a percentage rounded to the nearest integer, how much fuel is in the tank. If,
# though, 1% or less remains, output E instead to indicate that the tank is essentially empty. And if 99% or
# more remains, output F instead to indicate that the tank is essentially full.

def main():
    while True:
        x, y = get_fraction()
        if x <= y and y > 0:
            break
    operate(x,y)
    
def get_fraction():
    while True:
        try:
            prompt = (input("Fraction: "))
            x, y = prompt.split("/")
            x, y = int(x), int(y)
            return x,y
        except ValueError:
            print("x or y is not an integer")

def operate(x, y):
    fraction = int((x/y) * 100)
    if fraction >= 99:
        print("F")
    elif fraction <= 1:
        print("E")
    else:
        print(f"{fraction} %")

            
main()