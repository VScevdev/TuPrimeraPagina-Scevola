📌 Cómo correr el proyecto

Activar el entorno virtual:
venv\Scripts\activate

Ejecutar el servidor:
python manage.py runserver

Abrir en el navegador:
http://127.0.0.1:8000/

📌 Funcionalidades principales

El proyecto contiene 4 modelos:
Artist
Album
Song
Post

📌 Formularios

Se pueden crear nuevos elementos desde estas rutas:
Crear Artista → /artist/new/
Crear Álbum → /album/new/
Crear Canción → /song/new/
Crear Post → /post/new/

📌 Listados

Listado de artistas → /artists/
Listado de álbumes → /albums/
Listado de canciones → /songs/
Listado de posts → /posts/

Cada vista lista los elementos cargados en la base de datos.

📌 Buscador

En la vista de artistas hay un formulario de búsqueda que permite filtrar artistas por nombre:
/artists/?q=nombre

📌 Herencia de plantillas

El proyecto usa un base.html principal y el resto de páginas extienden ese template utilizando:
{% extends "base.html" %}

📌 Panel de administración

Se pueden administrar todos los modelos desde:
/admin/
(Es necesario crear un superusuario con python manage.py createsuperuser)