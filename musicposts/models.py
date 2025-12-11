from django.db import models

class Artist(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Album(models.Model):
    title = models.CharField(max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="albums")
    release_year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} - {self.artist.name}"


class Song(models.Model):
    title = models.CharField(max_length=200)
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name="songs")

    def __str__(self):
        return self.title


class Post(models.Model):
    POST_TYPES = [
        ('song', 'Song'),
        ('album', 'Album'),
        ('artist', 'Artist'),
    ]

    title = models.CharField(max_length=200)
    body = models.TextField()
    post_type = models.CharField(max_length=10, choices=POST_TYPES)

    artist = models.ForeignKey(Artist, null=True, blank=True, on_delete=models.SET_NULL)
    album = models.ForeignKey(Album, null=True, blank=True, on_delete=models.SET_NULL)
    song = models.ForeignKey(Song, null=True, blank=True, on_delete=models.SET_NULL)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
