import urllib.request
import json
import re

PLAYLIST_ID = "37i9dQZF1DWYtEjm4ihp5w"
url = f"https://open.spotify.com/embed/playlist/{PLAYLIST_ID}"

request = urllib.request.Request(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request, timeout=30) as response:
    html = response.read().decode("utf-8")
    print("HTTP Status:", response.status)

match = re.search(
    r'<script[^>]*id="__NEXT_DATA__"[^>]*>(.*?)</script>',
    html,
    re.DOTALL
)

if not match:
    raise SystemExit("No structured playlist data found.")

data = json.loads(match.group(1))

def find_tracks(obj):
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key == "trackList" and isinstance(value, list):
                return value
            result = find_tracks(value)
            if result:
                return result
    elif isinstance(obj, list):
        for item in obj:
            result = find_tracks(item)
            if result:
                return result
    return None

tracks = find_tracks(data)

if not tracks:
    raise SystemExit("No tracks found.")

print("Number of tracks:", len(tracks))

for i, track in enumerate(tracks, 1):
    title = track.get("title", "Unknown")
    artist = track.get("subtitle", "Unknown")
    print(f"{i:02d}. {artist} - {title}")
