import re
import sys

def main():
    print(count(input("Text: ")))

def count(s):
    n = 0
    for _ in s:
        if re.search(r".? um .?", s):
            n += 1
    return n

if __name__ == "__main__":
    main()