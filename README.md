# Biblioteca Paulo Coelho

Catálogo web de dos niveles (listado + detalle) sobre las obras de Paulo Coelho, construido con Django y Django Templates.

## Sobre el laboratorio

Este proyecto corresponde al laboratorio de la asignatura Desarrollo de Aplicaciones Web. La primera entrega consistió en construir un sitio multi-página usando un motor de plantillas del lado del servidor (sin frontend con JavaScript ni APIs): modelar una colección de datos con un identificador único y un campo anidado, mostrarla en una página de listado generada con un bucle, permitir acceder al detalle de cada elemento mediante una URL dinámica, resolver un condicional a partir de un campo numérico, y compartir un layout común (encabezado y pie de página) sin duplicar HTML entre páginas.

La segunda entrega, **"Conecta tu proyecto a una base relacional"**, consistió en reemplazar los datos escritos a mano por una base de datos relacional real:

- Se eligió **SQLite** como motor relacional, conectado mediante el **ORM de Django** (el driver/ORM propio del stack usado en la primera entrega).
- Se crearon dos tablas relacionadas: `Editorial` y `Libro` ([models.py](libros/models.py)), donde `Libro` tiene una **llave foránea** hacia `Editorial` (antes era un campo anidado tipo diccionario).
- Las vistas ([views.py](libros/views.py)) consultan esas tablas con el ORM (`Libro.objects.select_related("editorial")`) y las plantillas del listado y el detalle muestran esos datos reales de la base de datos — ya no hay datos escritos a mano en el código de las vistas ni de las plantillas.
- El catálogo original de 20 libros se conserva solo como **semilla** en [libros/cargas/data.py](libros/cargas/data.py), cargada a la base de datos una única vez con `python manage.py cargar_libros`; desde ahí en adelante los registros se administran (crean, editan, borran) desde el panel de `/admin/`.
- Las capturas de la carpeta `Evidencias/` (`EditorialDB.png`, `LibrosDB.png`) muestran las tablas con los datos ya cargados en la base de datos.

## Autor

**Tomás Uribe**
Estudiante de Ingeniería de Sistemas
Universidad Pontificia Bolivariana

## Tecnologías

- Python 3.13
- Django 6.1
- Django Templates
- HTML5 semántico + CSS (Flexbox)

## Estructura del proyecto (patrón MTV)

```
biblioteca_coelho/            proyecto Django (settings, urls raíz)
libros/                       app con la lógica del catálogo
  models.py                     Model: Editorial y Libro (ORM, con migraciones)
  migrations/                   migraciones de la base de datos
  cargas/data.py                 datos crudos del catálogo inicial (solo para la carga semilla)
  management/commands/          cargar_libros.py — siembra el catálogo inicial desde cargas/data.py
  views.py                      View: listado, detalle, autor
  urls.py                       rutas de la app
  admin.py                      registro de Editorial y Libro en el admin
  templates/libros/             Template: base.html, listado.html, detalle.html, autor.html, no_encontrado.html
  static/libros/                css e imágenes
Evidencias/                   capturas de pantalla del sitio funcionando
```

## Cómo correrlo

```bash
pip install django
python manage.py migrate
python manage.py cargar_libros   # siembra el catálogo de 20 libros en la base de datos
python manage.py createsuperuser
python manage.py runserver
```

Luego visita:

- `http://127.0.0.1:8000/` — redirige al catálogo
- `http://127.0.0.1:8000/libros/` — catálogo
- `http://127.0.0.1:8000/libros/1/` — detalle de un libro
- `http://127.0.0.1:8000/libros/autor/` — sobre Paulo Coelho
- `http://127.0.0.1:8000/admin/` — administración de libros y editoriales (requiere `createsuperuser`)

Los datos viven en la base de datos SQLite a través del ORM de Django (modelos `Editorial` y `Libro`); `libros/cargas/data.py` solo se usa como fuente inicial para el comando `cargar_libros`.

## Funcionalidad

- **Listado**: recorre todos los libros con un bucle y enlaza cada uno a su página de detalle.
- **Detalle con ruta dinámica**: cada libro tiene su propia URL (`/libros/<id>/`); si el id no existe, se muestra una página de "Libro no encontrado" con status 404.
- **Condicional en la plantilla**: según el número de páginas, muestra "Lectura rápida" o "Lectura extensa".
- **Layout compartido**: encabezado y pie de página definidos una sola vez en `base.html` y heredados por el resto de plantillas.
- **HTML5 semántico y Flexbox**: uso de `header`, `nav`, `main`, `section`, `article` y `footer`, con Flexbox en el catálogo y la sección del autor.
