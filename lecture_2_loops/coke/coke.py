# let's implement a program that prompts the user to insert a coin, one at a time, each time informing
# the user of the amount due. Once the user has inputted at least 50 cents, output how many cents in
# change the user is owed. Assume that the user will only input integers, and ignore any integer that
# isn’t an accepted denomination.


def main():
    coke()

def coke():
    coin_owed = 50
    while coin_owed > 0:
        print(f"Amount Due: {coin_owed}")
        coin = int(input("Insert coin: "))
        if coin in [5, 10, 25]:
            coin_owed = coin_owed - coin
            if coin_owed != 0:
                continue
            else:
                print(f"Changed owed: {coin_owed}")
        else:
            continue

main()