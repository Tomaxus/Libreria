from django.contrib import admin

from .models import Editorial, Libro


# Permite administrar las editoriales
admin.site.register(Editorial)

# Permite administrar los libros
admin.site.register(Libro)
