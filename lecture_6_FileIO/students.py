import csv


name = input("What's your name ? ")
house = input("Where's your home? ")

# pour ouvrir le fichier en ecriture et ajouter des noms
with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames = ["name", "house"])
    writer.writerow({"name" : name, "house" : house})

"""students = []
with open("students.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({"name" : row["name"], "house" : row["house"]})


for student in sorted(students, key=lambda student : student["name"]):
    print(f"{student["name"]} is from {student["house"]}")"""