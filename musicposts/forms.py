from django import forms
from .models import Artist, Album, Song, Post

class ArtistForm(forms.ModelForm):
    class Meta:
        model = Artist
        fields = '__all__'

class AlbumForm(forms.ModelForm):
    class Meta:
        model = Album
        fields = '__all__'

class SongForm(forms.ModelForm):
    class Meta:
        model = Song
        fields = '__all__'

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'
