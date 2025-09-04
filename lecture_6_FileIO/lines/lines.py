import sys

def main():
    user_file = get_filename()
    if is_file_exist(user_file):
        print(get_number(user_file))

def is_file_exist(filename):
    try:
        with open(filename, "r") as file:
            pass
    except FileNotFoundError as e:
        sys.exit(e)
    else: 
        return True
    
def get_filename():
    if len(sys.argv) > 2:
        sys.exit("Too many arguments")
    elif len(sys.argv) < 2:
        sys.exit("Too few arguments")
    else:
        if not sys.argv[1].endswith(('.py')):
            sys.exit('Not a python file')
        return sys.argv[1]
    
def get_number(filename):
    count, liste = 0, []
    with open(filename) as file:
        for _ in file:
            liste.append(_.rstrip())
    for _ in liste:
        if _.startswith(("#")) or len(_) == 0:
            continue
        else:
            count +=1
    return count

if __name__ == "__main__":
    main()