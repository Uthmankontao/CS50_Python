import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(s):
    if youtube := re.search(r"(?:src=\")?(https?://)(?:www\.)?(youtu\.be|youtube\.com)+(/)+embed/(\w+)\"?", s):
        if not "s" in youtube.group(1) or youtube.group(2) =="youtube.com":
            return f"URL: {"https://"+"youtu.be"+youtube.group(3)+youtube.group(4)}"
        else: return f"URL: {youtube.group(1)+youtube.group(2)+youtube.group(3)+youtube.group(4)}"

        
if __name__ == "__main__":
    main()
