import re

name = input("What's your name? ").strip()

if matches := re.search(r"(.+), *(.+)", name):
    last, first = matches.groups()
    name = f"{first} {last.title()}"

print(f"hello, {name}")