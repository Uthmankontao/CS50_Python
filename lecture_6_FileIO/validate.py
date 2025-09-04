import csv

def main():
    base_de_donnees  = insert_infos()
    write_csvfile("database.csv", base_de_donnees)

def insert_infos():
    base_de_donnees  = []
    try:
        n = int(input("How many customers to add ? "))
    except ValueError:
        print("This is not an integer")
    else:
        while n > 0:
            base_de_donnees.append({"firstname" : input("Your firstname: "),
                                    "lastname" : input("Your lastname: "),
                                    "origin" : input("Your origin: "),
                                    "city" : input("Your city : ")})
            n -= 1
    return base_de_donnees

def write_csvfile(filename, database):
    with open(filename, "a") as file:
        writer = csv.DictWriter(file, fieldnames=["firstname", "lastname", "origin", "city"])
        for _ in database:
            writer.writerow({"firstname" : _["firstname"], "lastname" : _["lastname"],
                            "origin" : _["origin"], "city" : _["city"]})
        
if __name__ == "__main__":
    main()