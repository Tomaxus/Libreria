# Biblioteca Paulo Coelho

Catálogo web de dos niveles (listado + detalle) sobre las obras de Paulo Coelho, construido con Django y Django Templates.

## Sobre el laboratorio

Este proyecto corresponde al laboratorio de la asignatura Desarrollo de Aplicaciones Web, cuyo objetivo es construir un sitio multi-página usando un motor de plantillas del lado del servidor (sin frontend con JavaScript ni APIs). El reto consiste en modelar una colección de datos con un identificador único y un campo anidado, mostrarla en una página de listado generada con un bucle, y permitir acceder al detalle de cada elemento mediante una URL dinámica. La plantilla de detalle resuelve además un condicional a partir de un campo numérico de los datos, y todo el sitio comparte un layout común (encabezado y pie de página) sin duplicar HTML entre páginas.

## Autor

**Tomás Uribe**
Estudiante de Ingeniería de Sistemas
Universidad Pontificia Bolivariana

## Tecnologías

- Python 3.13
- Django 6.1
- Django Templates
- HTML5 semántico + CSS (Flexbox)

## Estructura del proyecto

```
biblioteca_coelho/      proyecto Django (settings, urls)
libros/                 app con la lógica del catálogo
  data.py                lista de libros (datos en memoria, sin base de datos)
  views.py                listado, detalle, autor y no_encontrado
  urls.py                  rutas de la app
  templates/libros/         base.html, listado.html, detalle.html, autor.html, no_encontrado.html
  static/libros/               css e imágenes
Evidencias/              capturas de pantalla del sitio funcionando
```

## Cómo correrlo

```bash
pip install django
python manage.py runserver
```

Luego visita:

- `http://127.0.0.1:8000/` — redirige al catálogo
- `http://127.0.0.1:8000/libros/catalogo/` — catálogo
- `http://127.0.0.1:8000/libros/1/` — detalle de un libro
- `http://127.0.0.1:8000/libros/autor/` — sobre Paulo Coelho

No requiere `migrate`: los datos viven en `libros/data.py` como una lista de Python en memoria, no hay modelos ni base de datos.

## Funcionalidad

- **Listado**: recorre todos los libros con un bucle y enlaza cada uno a su página de detalle.
- **Detalle con ruta dinámica**: cada libro tiene su propia URL (`/libros/<id>/`); si el id no existe, se muestra una página de "Libro no encontrado" con status 404.
- **Condicional en la plantilla**: según el número de páginas, muestra "Lectura rápida" o "Lectura extensa".
- **Layout compartido**: encabezado y pie de página definidos una sola vez en `base.html` y heredados por el resto de plantillas.
- **HTML5 semántico y Flexbox**: uso de `header`, `nav`, `main`, `section`, `article` y `footer`, con Flexbox en el catálogo y la sección del autor.
