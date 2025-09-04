import csv

with open("database.csv") as file:
    reader = csv.DictReader(file)
    for _ in sorted(reader, key = lambda _ : _["Name"]):
        print(_['Firstname'])