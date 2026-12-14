import os
import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic

FILE = "browser.json"

# Troubleshooting - Check for browser.json before starting
if not os.path.exists(FILE):
    print("browser.json not found.")
    print("You need to authenticate with YouTube Music first.")
    print("Run one of these commands in your terminal from this project folder:\n")
    print("  Mac: pbpaste | ytmusicapi browser")
    print("  Windows: ytmusicapi browser\n")
    print("Copy the request headers from Firefox first.")
    print("This will create browser.json.")
    exit()

# Scraping Billboard Hot 100
date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")

header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:162.0) Gecko/20100101 Firefox/162.0"}
url = "https://www.billboard.com/charts/hot-100/" + date
response = requests.get(url=url, headers=header)

soup = BeautifulSoup(response.text, "html.parser")
song_names_spans = soup.select("li ul li h3")
song_names = [song.getText().strip() for song in song_names_spans]

# Youtube Music
yt = YTMusic(FILE)

# Verify authentication works
playlists = yt.get_library_playlists()
print(f"Found {len(playlists)} playlists in your library.")

PLAYLIST_NAME = f"{date} Billboard 100"

# Check if playlist exists
playlist_id = None
playlists = yt.get_library_playlists(limit=100)

for p in playlists:
    if p["title"] == PLAYLIST_NAME:
        playlist_id = p["playlistId"]
        break

if playlist_id:
    print("This playlist already exists.")
else:
    playlist_id = yt.create_playlist(
        PLAYLIST_NAME,
        f"Top songs from {date}",
        privacy_status="PRIVATE",
    )
    print("Playlist created.")

    for song in song_names:
        try:
            search_results = yt.search(song, filter="songs", limit=1)
            yt.add_playlist_items(playlist_id, [search_results[0]["videoId"]])
            print(f"Added: {song}")
        except Exception as e:
            print(f"Skipped: {song} | Reason: {e}")
