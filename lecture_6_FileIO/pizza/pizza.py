import sys
from tabulate import tabulate 
import csv

def main():
    try:
        user_file = get_filename()
        with open(user_file) as file:
            pass
    except FileNotFoundError:
        sys.exit("This file does not exist")
    else:
        get_menu(user_file)


def get_filename():
    if len(sys.argv) > 2:
        sys.exit("Too many arguments")
    elif len(sys.argv) < 2:
        sys.exit("Too few arguments")
    else:
        if not sys.argv[1].endswith(('.csv')):
            sys.exit('Not a csv file')
        return sys.argv[1]
    
def get_menu(filename):
    menu = {"Regular pizza" : [],
            "Small" : [],
            "Large" : []}
    with open(filename) as file:
        reader = csv.DictReader(file)
        for row in reader:
            menu["Regular pizza"].append(row["Regular Pizza"])
            menu["Small"].append(row["Small"])
            menu["Large"].append(row["Large"])
    print(tabulate(menu, headers="keys", tablefmt="grid"))

if __name__ == "__main__":
    main()