# let's implement a program that prompts the user for a date, anno Domini, in month-day-year order,
# formatted like 9/8/1636 or September 8, 1636, wherein the month in the latter might be any of the values
# in the list below:
# ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def main():
    month_ = 0
    while True:
        try:
            date = input("Date: ")
            for _ in date:
                # cas où les caractères sont séparés par des /
                if "/" in date: 
                    month_, day, year = date.split("/")
                    day, month_ = int(day), int(month_)
                # cas où les caractères sont séparés par , et espace
                elif "," in date:
                    month_day, year = date.split(",")
                    month, day = month_day.split(" ")
                    month = month.title()
                    year = year.strip()
                    day = int(day)
            if day > 31 or month_ > 12:
                continue
        except Exception as e:
            print(e)
        else:
            break
    
    if month_ in range(1,13):
        format_numeric(year, month_, day)
    else:
        format_alpha(year, month, day)
        


def format_numeric(year, month, day):
    month = int(month)
    if day <= 9 and month <= 9:
        print(f"{year}-0{month}-0{day}")
    elif day <= 9:
        print(f"{year}-{month}-0{day}")
    elif month <= 9:
        print(f"{year}-0{month}-{day}")
    else:
        print(f"{year}-{month}-{day}")


def format_alpha(year, month, day):
    months = {1:"January", 2:"February", 3:"March", 4:"April", 5:"May", 6:"June", 7:"July", 8:"August", 9:"September", 10:"October", 11:"November", 12:"December"}
    for i in months:
        if months[i] == month:
            if day <= 9 and i <= 9:
                print(f"{year}-0{i}-0{day}")
            elif day <= 9:
                print(f"{year}-{i}-0{day}")
            elif i <= 9:
                print(f"{year}-0{i}-{day}")
            else:
                print(f"{year}-{i}-{day}")


    
main()