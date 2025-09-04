# let's implement a program that enables a user to place an order, prompting them for items, one per line, until
# the user inputs control-d (which is a common way of ending one’s input to a program).


def main():

    total = 0
    menu = {
    "Baja Taco": 4.25, "Burrito": 7.50, "Bowl": 8.50, "Nachos": 11.00, "Quesadilla": 8.50,
    "Super Burrito": 8.50, "Super Quesadilla": 9.50, "Taco": 3.00, "Tortilla Salad": 8.00}

    while True:
        try:
            item = input("Item: ").title().strip()
            if item in menu:
                total += menu[item]
                print(f"Total: ${total:.2f}")
            else:
                continue        
        except EOFError:
            break
    
main()