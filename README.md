# 📚 Biblioteca de libros de Paulo Coelho

Aplicación web desarrollada con **Django** para consultar un catálogo de libros de Paulo Coelho, con **MongoDB Atlas** como base de datos.

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="Django" src="https://img.shields.io/badge/Django-6.1-092E20?logo=django&logoColor=white">
  <img alt="MongoDB Atlas" src="https://img.shields.io/badge/MongoDB-Atlas-47A248?logo=mongodb&logoColor=white">
</p>

## ✨ Vista previa

<table>
  <tr>
    <td align="center" width="50%">
      <img src="Evidencias/catalogo.png" width="100%" alt="Catálogo de libros"><br>
      <sub>Catálogo</sub>
    </td>
    <td align="center" width="50%">
      <img src="Evidencias/Autor.png" width="100%" alt="Página del autor"><br>
      <sub>Sobre el autor</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="Evidencias/LibroExtenso.png" width="100%" alt="Detalle de un libro"><br>
      <sub>Detalle de un libro</sub>
    </td>
    <td align="center" width="50%">
      <img src="Evidencias/Error.png" width="100%" alt="Página de error 404"><br>
      <sub>Libro no encontrado</sub>
    </td>
  </tr>
</table>

## 🧱 Stack

- **Django**, usado como framework completo con **Django Templates**: el HTML se renderiza en el servidor, sin frontend separado ni API.
- **MongoDB Atlas** como única base de datos. Con `django-mongodb-backend`, el ORM de Django (`Model`, `objects.all()`, `ForeignKey`, formularios, etc.) funciona igual que siempre, pero cada modelo se guarda como una **colección** de Mongo en lugar de una tabla SQL.
- No se usa SQLite ni el panel de administración de Django: toda la persistencia vive en Atlas.

<p align="center">
  <img src="Evidencias/LibrosMongo.png" width="80%" alt="Colección libros_libro en MongoDB Atlas"><br>
  <sub>Colección <code>libros_libro</code> en el Data Explorer de Atlas</sub>
</p>

## 🗂️ Estructura

```text
devconf/       configuración del proyecto (settings, urls raíz, wsgi/asgi)
devconfsite/    modelos, vistas, URLs, plantillas y archivos estáticos
Evidencias/     capturas del proyecto
```

Dentro de `devconfsite/`:

| Carpeta / archivo | Contenido |
|---|---|
| `models.py` | `Editorial` y `Libro`, mapeados a las colecciones `libros_editorial` y `libros_libro` en Atlas |
| `views.py` | Funciones que consultan Mongo a través del ORM y renderizan una plantilla |
| `templates/` | Un archivo `.html` por vista, todos heredando de `base.html` |
| `static/css/` | Un archivo CSS por plantilla, más `base.css` con los estilos compartidos (layout, botones, tipografía) |

## 🚀 Instalación y ejecución

1. Instala las dependencias:

  ```bash
  pip install -r requirements.txt
  ```

2. Configura `MONGODB_URI` (y opcionalmente `MONGODB_NAME`) en el archivo `.env` con los datos de tu cluster de Atlas.

3. Inicia el servidor:

  ```bash
  python manage.py runserver
  ```

## 🔗 Rutas principales

| Ruta | Descripción |
|---|---|
| `/` | Redirige al catálogo |
| `/libros/` | Muestra todos los libros |
| `/libros/<object-id>/` | Detalle de un libro |
| `/libros/autor/` | Información sobre Paulo Coelho |
| `/libros/editoriales/` | Editoriales registradas |

## 👤 Autor

Tomás Uribe Sánchez<br>
Estudiante de Ingeniería de Sistemas e Informática<br>
Universidad Pontificia Bolivariana
