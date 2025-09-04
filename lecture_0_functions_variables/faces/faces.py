# let's implement a function called convert that accepts as str input and returns that same input with any :) converted 
# to 🙂 and any :( to 🙁. All other text should be returned unchanged.

def main():
    userInput = input()
    output = convert(userInput)
    print(output)

# convert the feeling to emoji
def convert(texte):
    texte = texte.replace(':)', "🙂")
    texte = texte.replace(':(', "🙁")
    return texte

main()