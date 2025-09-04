students = ["Hermione", "Harry", "Ron"]

for student in students:
    print(student)

print("\nto bring an order...\n ")

for i in range(len(students)):
    print(i+1, students[i], sep=": ")

print()

students = {
    "Hermione" : "Gryffindor",
    "Harry" : "Gryffindor",
    "Ron" :  "Gryffindor",
    "Draco" : "Slytherin"
}

for student in students:
    print(student, students[student], sep=": ")

print("A lot of data associated...\n")

students = [
    {"name" : "Hermione", "house": "Gryffindor", "patronus" : "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus" : "Stag"},
    {"name" : "Ron", "house": "Gryffindor", "patronus" : "Jack Russel terrier"},
    {"name": "Draco", "house" : "Slytherin", "patronus" : None}
]

for student in students:
    print(f"name : {student["name"]}, house : {student["house"]}, patronus : {student["patronus"]}", sep=', ')