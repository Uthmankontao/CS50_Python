def main():
    prompt = (input("Fraction: "))
    convert(prompt)

    

def convert(fraction):
    while True:
        try:  
            x, y = fraction.split("/")
            x, y = int(x), int(y)
        except ValueError:
            print("x or y is not an integer")
            break
        else:
            if x <= y:
                try:
                    result = int((x/y) * 100)
                    print(gauge(result))
                    break
                except ZeroDivisionError:
                    print("Can't divide by 0.")
                    break
            else:
                fraction = prompt = (input("Fraction: "))

def gauge(percentage):
    if percentage >= 99:
        return f"F"
    elif percentage <= 1:
        return f"E"
    else:
        return f"{percentage}%"
    

if __name__ == "__main__":
    main()