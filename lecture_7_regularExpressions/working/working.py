import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    try:
        if not re.search(r"^[0-9][0-9]?:?[0-9]?[0-9]? (AM|PM) to [0-9][0-9]?:?[0-9]?[0-9]? (AM|PM)$", s):
            raise ValueError("Value Error: Your format is not right!")
        else:
            start, end = s.split("to")
            start, end = start.strip(), end.strip()
            start, start_ext = start.split(" ")
            if re.search(r":", start):
                start_h, start_m = start.split(":")
            else:
                start_h = start
                start_m = 0
            end, end_ext = end.split(" ")
            if re.search(r":", end):
                end_h, end_m = end.split(":")
            else: 
                end_h = end
                end_m = 0
            try:
                hours = {}
                if (0<=int(start_m)<=59 and 0<=int(start_h)<=12) and ((0<=int(end_m)<=59 and 0<=int(end_h)<=12)):
                    hours['start_h'], hours["start_m"] = int(start_h), int(start_m)
                    hours["end_h"], hours["end_m"] = int(end_h), int(end_m)
                else: raise ValueError("Value Error with given hours")
            except ValueError as e:
                sys.exit(e)
            else:
                if start_ext == "AM" and end_ext == "PM":
                    if hours["end_h"] == 12:
                        return f"{hours['start_h']}:{f"{hours['start_m']:02}"} to {hours['end_h']}:{f"{hours['end_m']:02}"}"
                    elif hours['start_h'] == 12:
                        return f"{hours['start_h']-12}:{f"{hours['start_m']:02}"} to {hours['end_h']}:{f"{hours['end_m']:02}"}"
                    else: return f"{f"{hours['start_h']:02}"}:{f"{hours['start_m']:02}"} to {f"{hours['end_h']+12:02}"}:{f"{hours['end_m']:02}"}"
                elif start_ext == "PM" and end_ext == "AM":
                    if hours["start_h"] == 12:
                        return f"{hours['start_h']}:{f"{hours['start_m']:02}"} to {hours['end_h']-12}:{f"{hours['end_m']:02}"}"
                    return f"{hours['start_h']+12}:{f"{hours['start_m']:02}"} to {hours['end_h']}:{f"{hours['end_m']:02}"}"
                elif start_ext == "AM" and end_ext == "AM":
                    if hours['start_h'] == 12 or hours["end_h"] == 12:
                        return f"{hours['start_h']-12}:{f"{hours['start_m']:02}"} to {hours['end_h']-12}:{f"{hours['end_m']:02}"}"
                    else: return f"{hours['start_h']}:{f"{hours['start_m']:02}"} to {hours['end_h']}:{f"{hours['end_m']:02}"}"
                else:
                    if hours['start_h'] == 12 and hours["end_h"] == 12:
                        return f"{hours['start_h']}:{f"{hours['start_m']:02}"} to {hours['end_h']}:{f"{hours['end_m']:02}"}"
                    elif hours['start_h'] == 12:
                        return f"{hours['start_h']}:{f"{hours['start_m']:02}"} to {hours['end_h']+12}:{f"{hours['end_m']:02}"}"
                    elif hours["end_h"] == 12:
                        return f"{hours['start_h']+12}:{f"{hours['start_m']:02}"} to {hours['end_h']}:{f"{hours['end_m']:02}"}"
                    else:
                        return f"{hours['start_h']+12}:{f"{hours['start_m']:02}"} to {hours['end_h']+12}:{f"{hours['end_m']:02}"}"
    except ValueError as e:
        sys.exit(e)
if __name__ == "__main__":
    main()
