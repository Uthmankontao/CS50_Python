import sys
import csv

def main():
    input_file, output_file = get_files()
    if is_readable(input_file):
        output_file = get_scourgify(input_file, output_file)
    with open(output_file) as file:
        for row in file:
            print(row.rstrip())

def get_files():
    if len(sys.argv) > 3:
        sys.exit("Too much arguments")
    elif len(sys.argv) < 3:
        sys.exit("Too few arguments")
    else:
        if sys.argv[1].endswith((".csv")) and sys.argv[2].endswith((".csv")):
            return sys.argv[1], sys.argv[2]
        else:
            sys.exit("Not a csv file.")

def is_readable(input_file):
    try:
        with open(input_file) as file:
            pass
    except FileNotFoundError:
        sys.exit(f"{input_file} is not readable")
    return True

def get_scourgify(input_filename, output_filename):
    table = []
    with open(input_filename) as file:
        reader = csv.DictReader(file)
        for row in reader:
            first_name, last_name = row["name"].split(", ")
            table.append({"first_name": first_name, "last_name": last_name, "house": row["house"]})
    
    with open(output_filename, "a") as file: 
        for _ in table:
            writer = csv.DictWriter(file, fieldnames=["first_name", "last_name", "house"])
            writer.writerow({"first_name" : _["first_name"], "last_name" : _["last_name"], "house" : _["house"]})
    
    return output_filename
            





if __name__ == "__main__":
    main()