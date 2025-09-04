# let's implement that prompts a user for a greeting. If the greeting starts with "hello", output "$0", if the
# greeting starts with a "h" (but not "hello") output "$20". Otherwise output $100.

def main():
    greeting = input("Greeting: ").lstrip()
    greet(greeting)
    

def greet(word):
    if word.startswith(('hello', "Hello")):
        print("$0")
    elif word.startswith(('h', 'H')) and (word != "hello" or word != "Hello"):
        print("$20")
    else:
        print("$100")   



main()