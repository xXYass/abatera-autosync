import urllib.request
import urllib.parse
import json
import time

tracks = [
    ("Shaw, Inkonnu", "PARANOÏAQUE"),
    ("7ari", "Khlini Nassi"),
    ("Dada", "J'en ai marre")
]

for artist, title in tracks:
    params = urllib.parse.urlencode({
        "term": f"{artist} {title}",
        "country": "FR",
        "media": "music",
        "entity": "song",
        "limit": 5
    })

    url = f"https://itunes.apple.com/search?{params}"

    with urllib.request.urlopen(url, timeout=30) as response:
        data = json.load(response)

    print(f"\nSearching: {artist} - {title}")

    if not data["results"]:
        print("No match found")
    else:
        for result in data["results"]:
            print(
                result.get("artistName"),
                "-",
                result.get("trackName"),
                "| ID:",
                result.get("trackId")
            )

    time.sleep(3)
