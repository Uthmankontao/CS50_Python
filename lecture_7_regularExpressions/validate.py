import re

email = input("Your email: ")

if re.search(r"^\w+@\w+(\w|-|\.)+?\.(edu|com|org|fr)$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")