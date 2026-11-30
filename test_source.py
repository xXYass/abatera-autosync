
import urllib.request
import urllib.error

PLAYLIST_ID = "37i9dQZF1DWYtEjm4ihp5w"

url = (
    "https://open.spotify.com/oembed"
    "?url=https://open.spotify.com/playlist/"
    + PLAYLIST_ID
)

try:
    with urllib.request.urlopen(url, timeout=30) as response:
        print("Status:", response.status)
        print(response.read().decode("utf-8"))
except urllib.error.HTTPError as error:
    print("HTTP error:", error.code)
    raise
