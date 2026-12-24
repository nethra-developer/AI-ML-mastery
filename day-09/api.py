import requests
import sys

if len(sys.argv) != 2:
    sys.exit("Too few words.")

response = requests.get(f"https://itunes.apple.com/search?entity=song&limit=10&term={sys.argv[1]}")

data = response.json()

for song in data["results"] :
    print(song["trackName"])



             