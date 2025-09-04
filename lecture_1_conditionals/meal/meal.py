# let's implement a program that prompts the user for a time and outputs whether it's breakfast time, lunch time, or 
# dinner time. If it's not time for a meal, don't output anything at all.

def main():
    heure = input('What time is it ? ')
    heure= heure.partition(" ")
    if heure[-1] != "":
         mealTime_2(heure[0], heure[-1])
    else:
         mealTime(heure[0])

def convert(time):
    heure, minute = time.split(":")
    return ((int(heure) * 60) + int(minute)) / 60

def mealTime(time):
        heure = convert(time)
        if 7 <= heure <= 8:
            print("breakfast time")
        elif 12 <= heure <= 13:
            print("lunch time")
        elif 18 <= heure <= 19:
            print("dinner time")

def mealTime_2(time, moment):
        heure = convert(time)
        if 7 <= heure <= 8 and moment == "a.m":
            print("breakfast time")
        elif 12 <= heure <= 13 and moment == "p.m":
            print("lunch time")
        elif 6 <= heure <= 7 and moment == "p.m":
            print("dinner time")

main()
