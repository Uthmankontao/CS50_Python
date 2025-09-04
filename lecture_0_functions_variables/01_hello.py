# Python est un programme ou (langage interprété) qui lis les fichiers python et les transforme en langage machine pour être exécuté.

# Ask user for their name
#name = input("What's your name ? ").strip().title() # this is very readable

# remove the whitespace from str
#name = name.strip()

#Capitalize user's name
#name = name.capitalize()
#name = name.title()

# Split user's name into first and lastname
#fisrt, last = name.split(' ')

# Say hello to the user
#print("hello,", name, sep=' ')
#print("hello, my \"friend\"")
#print(f"hello, {fisrt}")


def main():
    name = input("What's your name ? ").strip().title()
    hello(name)

def hello(to='world'):
    print("hello,", to)

main()