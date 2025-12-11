from django.shortcuts import render, redirect
from .forms import ArtistForm, AlbumForm, SongForm, PostForm
from .models import Artist, Album, Song, Post
from django.db.models import Q

def home(request):
    return render(request, "home.html")

# ---- FORMULARIOS ----

def create_artist(request):
    if request.method == "POST":
        form = ArtistForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("artist_list")
    else:
        form = ArtistForm()
    return render(request, "create_artist.html", {"form": form})

def create_album(request):
    if request.method == "POST":
        form = AlbumForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("album_list")
    else:
        form = AlbumForm()
    return render(request, "create_album.html", {"form": form})

def create_song(request):
    if request.method == "POST":
        form = SongForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("song_list")
    else:
        form = SongForm()
    return render(request, "create_song.html", {"form": form})

def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("post_list")
    else:
        form = PostForm()
    return render(request, "create_post.html", {"form": form})


# ---- LISTAS PUBLICAS ----

def artist_list(request):
    query = request.GET.get("q")
    artists = Artist.objects.all()

    if query:
        artists = artists.filter(
            Q(name__icontains=query)
        )

    return render(request, "artist_list.html", {"artists": artists})

def album_list(request):
    query = request.GET.get("q")
    albums = Album.objects.all()

    if query:
        albums = albums.filter(
            Q(title__icontains=query) |
            Q(artist__name__icontains=query)
        )

    return render(request, "album_list.html", {"albums": albums})

def song_list(request):
    query = request.GET.get("q")
    songs = Song.objects.all()

    if query:
        songs = songs.filter(
            Q(title__icontains=query) |
            Q(album__title__icontains=query) |
            Q(album__artist__name__icontains=query)
        )

    return render(request, "song_list.html", {"songs": songs})


def post_list(request):
    posts = Post.objects.all()
    return render(request, "post_list.html", {"posts": posts})

# ---- DETALLES ----

def artist_detail(request, pk):
    artist = Artist.objects.get(pk=pk)
    return render(request, "artist_detail.html", {"artist": artist})

def album_detail(request, pk):
    album = Album.objects.get(pk=pk)
    return render(request, "album_detail.html", {"album": album})

def song_detail(request, pk):
    song = Song.objects.get(pk=pk)
    return render(request, "song_detail.html", {"song": song})

def post_detail(request, pk):
    post = Post.objects.get(pk=pk)
    return render(request, "post_detail.html", {"post": post})