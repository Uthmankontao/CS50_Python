import requests
import sys
import json

if len(sys.argv) != 2:
    sys.exit()
try:
    response = requests.get("https://itunes.apple.com/search?entity=song&limit=10&term=" + sys.argv[1])
except IndexError:
    sys.exit("Out of range")
else:
    o = response.json()

print(o)
for result in o["results"]:
    print(result['trackName'])