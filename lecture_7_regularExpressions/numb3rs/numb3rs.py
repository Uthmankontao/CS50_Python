import re
import sys

def main():
    print(validate(input("IPv4 adress: ")))

def validate(ip):
    if matches := re.search(r"^([0-9][0-9]?[0-9]?)\.([0-9][0-9]?[0-9]?)\.([0-9][0-9]?[0-9]?)\.([0-9][0-9]?[0-9]?)$", ip):
        for _ in matches.groups():
            if (_[:2] == "00") or ((_:= int(_)) > 255):
                sys.exit(False)
        return True       
    sys.exit(False)


if __name__ == "__main__":
    main()