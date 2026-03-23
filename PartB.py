import unittest
from PartA import Artist, Song, Album, Playlist

class TestMusicSystem(unittest.TestCase):

    def test_artist(self):
        artist = Artist("Test", "2000", "UK")
        self.assertEqual(artist.name, "Test")

    def test_song(self):
        song = Song("Title", "Artist", 2020)
        self.assertEqual(song.title, "Title")

    def test_album(self):
        album = Album("Album", "Artist", 2020)
        album.add_song("Song1", 2020)
        self.assertEqual(len(album.songs), 1)

    def test_playlist(self):
        playlist = Playlist("My List")
        song = Song("TestSong", "Artist", 2020)
        playlist.add_song(song)
        self.assertEqual(len(playlist.songs), 1)

if __name__ == "__main__":
    unittest.main()