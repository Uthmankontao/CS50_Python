n = int(input("how many name do you want to add? "))
if n != 0:
    with open("names.txt", "a") as file:
        for i in range(n):
            file.write(f"{input("What's your name? ")}\n")


with open("names.txt", "r") as file:
    for line in sorted(file):
        print(line.rstrip())






    