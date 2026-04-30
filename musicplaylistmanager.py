import random
import json

playlist = []
favourites = []
recently_played = []

# Load playlist from file
def load_playlist():
    global playlist
    try:
        with open("playlist.json", "r") as file:
            playlist = json.load(file)
    except:
        playlist = []

# Save playlist to file
def save_playlist():
    with open("playlist.json", "w") as file:
        json.dump(playlist, file)

# Add song
def add_song():
    title = input("Enter song title: ")
    artist = input("Enter artist name: ")
    playlist.append({"title": title, "artist": artist})
    print("Song added successfully!")

# View playlist
def view_playlist():
    if not playlist:
        print("Playlist is empty.")
        return
    for i, song in enumerate(playlist, 1):
        print(f"{i}. {song['title']} by {song['artist']}")

# Delete song
def delete_song():
    view_playlist()
    try:
        index = int(input("Enter song number to delete: ")) - 1
        removed = playlist.pop(index)
        print(f"Removed {removed['title']}")
    except:
        print("Invalid choice")

# Search song
def search_song():
    keyword = input("Enter title or artist to search: ").lower()
    found = False
    for song in playlist:
        if keyword in song['title'].lower() or keyword in song['artist'].lower():
            print(f"{song['title']} by {song['artist']}")
            found = True
    if not found:
        print("No song found")

# Shuffle playlist
def shuffle_playlist():
    random.shuffle(playlist)
    print("Playlist shuffled!")

# Favourite song
def add_favourite():
    view_playlist()
    try:
        index = int(input("Enter song number to favourite: ")) - 1
        favourites.append(playlist[index])
        print("Added to favourites!")
    except:
        print("Invalid choice")

# Recently played
def play_song():
    view_playlist()
    try:
        index = int(input("Enter song number to play: ")) - 1
        song = playlist[index]
        recently_played.append(song)
        if len(recently_played) > 5:
            recently_played.pop(0)
        print(f"Playing {song['title']}...")
    except:
        print("Invalid choice")

def view_recent():
    print("Recently Played:")
    for song in recently_played:
        print(f"{song['title']} by {song['artist']}")

# Menu
def main():
    load_playlist()
    while True:
        print("\n--- Music Playlist Manager ---")
        print("1. Add Song")
        print("2. View Playlist")
        print("3. Delete Song")
        print("4. Search Song")
        print("5. Shuffle Playlist")
        print("6. Add to Favourites")
        print("7. Play Song")
        print("8. View Recently Played")
        print("9. Save & Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_song()
        elif choice == "2":
            view_playlist()
        elif choice == "3":
            delete_song()
        elif choice == "4":
            search_song()
        elif choice == "5":
            shuffle_playlist()
        elif choice == "6":
            add_favourite()
        elif choice == "7":
            play_song()
        elif choice == "8":
            view_recent()
        elif choice == "9":
            save_playlist()
            print("Playlist saved. Exiting...")
            break
        else:
            print("Invalid choice")

main()
