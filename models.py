from django.db import models

class Artist(models.Model):
    name = models.CharField(max_length=100)
    dob = models.CharField(max_length=50)
    country = models.CharField(max_length=50)

class Album(models.Model):
    title = models.CharField(max_length=100)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    year = models.IntegerField()

class Song(models.Model):
    title = models.CharField(max_length=100)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    album = models.ForeignKey(Album, on_delete=models.CASCADE)
    year = models.IntegerField()

class Playlist(models.Model):
    title = models.CharField(max_length=100)
    songs = models.ManyToManyField(Song)