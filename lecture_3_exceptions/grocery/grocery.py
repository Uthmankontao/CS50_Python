# let's implement a program that prompts the user for items, one per line, until the user inputs control-d 
# (which is a common way of ending one’s input to a program). Then output the user’s grocery list in all uppercase,
# sorted alphabetically by item, prefixing each line with the number of times the user inputted that item.
# No need to pluralize the items. Treat the user’s input case-insensitively.

def main():
    items_list = []
    while True:
        try:
            item = input("")
        except EOFError:
            break
        else:
            items_list.append(item)
    grocery(items_list)

def grocery(list_grocery):
    dict_items = {}
    for i in list_grocery:
        dict_items[i] = list_grocery.count(i)
    dict_items = dict(sorted(dict_items.items()))
    for k,v in dict_items.items():
        print(f"{v} {k.upper()}")


main()