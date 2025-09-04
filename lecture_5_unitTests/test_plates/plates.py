def main():
    plate = input("plate: ")
    print(is_valid(plate))


def is_valid(s):
    liste = is_zero(s)
    if (2 <= len(s) <= 6 and s[:2].isalpha()) and (s[-1].isnumeric() or s[:].isalpha()) and (not liste or liste[0] != 0) and (is_ponctuation(s)):
        return True
    else:
        return False

def is_ponctuation(s):
    for i in [" ", ",", "."]:
        if i in s:
            return False
    return True
      
def is_zero(s):
    liste = []
    for i in s:
        if i.isnumeric():
            liste.append(int(i))
        else:
            continue
    return liste



if __name__ ==  "__main__":
    main()