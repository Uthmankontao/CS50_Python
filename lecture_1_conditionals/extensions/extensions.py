# let's implement a program that prompts the user for the name of a file and then outputs that file's media type if the
# file's name ends, case-insensitively, in any of these suffixes: .gif, .jpeg, .png, .pdf, .txt, .zip

def main():
    file = input("File name: ")
    mediaType(file)


def mediaType(filename):
    if filename.endswith('.gif'):
        print("image/gif")
    elif filename.endswith(".jpeg"):
        print("image/jpeg")
    elif filename.endswith(".png"):
        print("image/png")
    elif filename.endswith(".pdf"):
        print("application/pdf")
    elif filename.endswith(".txt"):
        print("text/txt")
    elif filename.endswith(".zip"):
        print("application/zip")
    else:
        print("application/octet-stream")

main()