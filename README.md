# Biblioteca de libors de Paulo Coelho

Aplicación web desarrollada con Django para consultar un catálogo de libros de Paulo Coelho.

## Tecnologías

- Python 3.13
- Django 6.1
- MongoDB para los modelos `Libro` y `Editorial`
- SQLite para los modelos internos de Django
- HTML y CSS con Django Templates

## Estructura

```text
biblioteca_coelho/   configuración del proyecto
libros/              modelos, vistas, URLs, plantillas y archivos estáticos
carga_datos/         datos iniciales y script de carga
Evidencias/          capturas del proyecto
```

## Instalación y ejecución

1. Instala las dependencias:

  ```bash
  pip install -r requirements.txt
  ```

2. Configura la variable `MONGODB_URI` en el archivo `.env`.

3. Ejecuta las migraciones:

  ```bash
  python manage.py migrate
  ```

4. Carga los libros iniciales en MongoDB:

  ```bash
  python carga_datos/cargar_libros.py
  ```

5. Inicia el servidor:

  ```bash
  python manage.py runserver
  ```

## Rutas principales

- `/` redirige al catálogo.
- `/libros/` muestra todos los libros.
- `/libros/<object-id>/` muestra el detalle de un libro.
- `/libros/autor/` muestra información sobre Paulo Coelho.
- `/admin/` abre el panel de administración de Django.

## Autor

Tomás Uribe Sánchez<br>
Estudiante de Ingeniería de Sistemas e Informática<br>
Universidad Pontificia Bolivariana


