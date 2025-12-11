from django.urls import path
from . import views

urlpatterns = [
    # Formularios
    path('artist/new/', views.create_artist, name='create_artist'),
    path('album/new/', views.create_album, name='create_album'),
    path('song/new/', views.create_song, name='create_song'),
    path('post/new/', views.create_post, name='create_post'),

    # Listas públicas
    path('artists/', views.artist_list, name='artist_list'),
    path('albums/', views.album_list, name='album_list'),
    path('songs/', views.song_list, name='song_list'),
    path('posts/', views.post_list, name='post_list'),

    # Detalles
    path('artist/<int:pk>/', views.artist_detail, name='artist_detail'),
    path('album/<int:pk>/', views.album_detail, name='album_detail'),
    path('song/<int:pk>/', views.song_detail, name='song_detail'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),

]