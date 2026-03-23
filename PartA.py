import random

class Artist:
    def __init__(self, name, dob, country):
        self.name = name
        self.dob = dob
        self.country = country
        self.albums = []
        self.songs = []

    def add_album(self, album):
        self.albums.append(album)

    def add_song(self, song):
        self.songs.append(song)

    def display_info(self):
        print(self.name, self.dob, self.country)
        print("Albums:", self.albums)
        print("Songs:", self.songs)


class Song:
    def __init__(self, title, artist_name, year):
        self.title = title
        self.artist_name = artist_name
        self.year = year

    def display_info(self):
        print(self.title, self.artist_name, self.year)


class Album:
    def __init__(self, title, artist_name, year):
        self.title = title
        self.artist_name = artist_name
        self.year = year
        self.songs = []

    def add_song(self, title, year):
        song = Song(title, self.artist_name, year)
        self.songs.append(song)

    def display_info(self):
        print(self.title, self.artist_name, self.year)
        print("Songs:", self.songs)


class Playlist:
    def __init__(self, title):
        self.title = title
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)

    def print_all_song(self):
        for s in self.songs:
            print(s.title)

    def sort_playlist(self, order='ASC'):
        self.songs.sort(key=lambda x: x.title, reverse=(order=='DES'))

    def shuffle_playlist(self):
        random.shuffle(self.songs)


# DEMO (important for marks)
artist = Artist("Taylor Swift", "1989", "USA")

album = Album("1989 Album", "Taylor Swift", 2014)
album.add_song("Shake It Off", 2014)
album.add_song("Blank Space", 2014)

artist.add_album(album)

for s in album.songs:
    artist.add_song(s)

playlist = Playlist("My Playlist")

for s in album.songs:
    playlist.add_song(s)

playlist.print_all_song()