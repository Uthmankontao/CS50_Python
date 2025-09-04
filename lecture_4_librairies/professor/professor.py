import random

def main():
    level = get_level()
    generate_integer(level)

def get_level():
    while True:
        try: 
            level = int(input("level: "))
            if level not in [1, 2, 3]:
                continue
            else:
                break
        except ValueError:
            continue
    return level

def generate_integer(level):
    operation = 10
    score = 0
    essai = 3
    while operation >= 1:
        x = random.randint(1, 10)
        y = random.randint(1, 10)
        try:
            result = int(input(f"{x} + {y} = "))
            if (x+y) == result:
                score += 1
                operation-= 1
            else:
                while essai > 1:
                    try:
                        print("EEE")
                        result = int(input(f"{x} + {y} = "))
                        if result == (x+y):
                            score += 1
                            break
                        elif result != (x+y):
                            essai -= 1
                            if essai == 1:
                                print("EEE")
                                print(f"{x} + {y} = {x+y}")
                                break    
                    except ValueError:
                        continue
                operation -= 1
            essai = 3
        except ValueError:
            continue
                      
            
    print(f"Score = {score}")
        

if __name__ == "__main__":
    main()