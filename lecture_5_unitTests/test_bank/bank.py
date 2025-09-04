def main():
    while True:
        try:
            my_greeting = input("Greeting: ")
            if my_greeting.isnumeric():
                continue
        except ValueError:
            pass
        else:
            break
    print(value(my_greeting))



def value(greeting):
    greet_liste = ["hello", "HELLO", "Hello"]
    greet_split = greeting.split(" ")

    for i in greet_liste:
        if i in greet_split:
            return 0

    for i in greet_split:
        if i.startswith(("h", "H")) and i not in greet_liste:
            return 20
        else:
            return 100


if __name__ == "__main__":
    main()