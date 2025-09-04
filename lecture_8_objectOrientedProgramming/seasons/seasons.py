from datetime import date
import re
import sys
import inflect


def main():
    minutes = (convert(input("Date of Birth: ")))
    p = inflect.engine()
    print(f"{p.number_to_words(minutes, andword="")} minutes")

def convert(date_of_birth):
    if re.search(r"^(?:\d{1,4})(-|/)(0?[0-9]|1[0-2])(-|/)(0?[1-9]|[1-2][0-9]|3[0-1])$", date_of_birth):
        if "-" in date_of_birth:
            year, month, day = date_of_birth.split("-")
        else:
            year, month, day = date_of_birth.split("/")
        year, month, day = int(year), int(month), int(day)
        birthday = date(year, month, day)
        today = date.today()
        time_from_birthday = abs(today - birthday)
        return int((time_from_birthday.days*24)*60)
    else: 
        return f"Invalid date"



if __name__ == "__main__":
    main()