'''
Ryan Gardanier
IS 303
Playlist - this program will creat a playlist of songs and allow the user to add, remove, and view the playlist.

inputs:
- song name
- artist name
- if favorited 
 
processes:
- Song class: stores title, lengh of song, artist, and if favorited. can toggle favorited status.
- playlist class: stores a list of songs, duration of playlist, can add songs, find the longest song, store in a list a song of specific artist

outputs:
- each songs info, duration of playlist, longest song, list of songs by specific artist
'''

class Song:
    def __init__(self, song_title, length, artist_name, favorited=False):
        self.song_title = song_title
        self.length = length
        self.artist_name = artist_name
        self.favorited = favorited
    
    def toggle_favorited(self):
        self.favorited = not self.favorited

    def __str__(self):
        star = '*' if self.favorited else ''
        return f"song name {star}{self.song_title} | artist {self.artist_name} | length {self.length}|"
    
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
    
    def add_song(self, song):
        self.songs.append(song)
        
    def longest_song(self):
        if not self.songs:
            return None
        longest = self.songs[0]
        for song in self.songs:
            if song.length > longest.length:
                longest = song
        return longest
    
    def get_duration(self):
        total = 0
        for song in self.songs:
            total += song.length
        return total
    
    def find_songs_by_artist(self, artist_name):
        list_of_songs_by_artist = []
        for song in self.songs:
            if song.artist_name.lower() == artist_name.lower():
                list_of_songs_by_artist.append(song)
        return list_of_songs_by_artist
    
    def __str__(self):
        header = f"Playlist: {self.name}| Total songs: {len(self.songs)}| Total duration: {self.get_duration()} minutes."
        song_list = ''
        for song in self.songs:
            song_list += f'\n -{song}'
        return header + song_list

# ----main flow-----
playlist_name = input("What do you want the name of your playlist to be?: ")
my_playlist = Playlist(playlist_name)

print("Let's add some songs! Please press the enter button when you are done entering songs.")
while True:
    title = input("What is the name of the song?: ")
    if title == '':
        break
    length = float(input("How long is your song? Please enter in minutes: "))
    artist = input("Who is the band or artist?: ")
    fav_input = input("Do you want this song to be in your favorites? (yes or no): ")
    favorited = fav_input.lower() == 'yes'

    new_song = Song(title, length, artist, favorited)
    my_playlist.add_song(new_song)

print('\n ---------Here is your playlist----------')
print(my_playlist)
longest = my_playlist.longest_song()
if longest:
    print(f"Longest song: {longest}")

artist_name = input("Enter an artist name to find their songs in the playlist: ")
songs_by_artist = my_playlist.find_songs_by_artist(artist_name)
if songs_by_artist:
    print(f"Songs by {artist_name}:")
    for song in songs_by_artist:
        print(f" - {song}")
else:
    print(f"No songs by {artist_name} found in the playlist.")