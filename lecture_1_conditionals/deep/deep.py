# let's implement a program that prompts the user for the answer to the great Question of Life, Universe and Everything, 
# outputting "Yes" if the user inputs 42 or fourty-two or fourty two. Otherwise output "NO" 

def main():
    userInput = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ")
    if good_answer(userInput):
        print("Yes")
    else:
        print("No")


def good_answer(answer):
    match answer:
        case "42" | "fourty-two" | "fourty two":
            return True
        


main()