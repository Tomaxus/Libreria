from django.shortcuts import render

from .models import Libro


# Muestra todos los libros
def listado(request):
    libros = (
        Libro.objects.using("mongodb")
        .select_related("editorial")
        .all()
    )

    return render(request, "libros/listado.html", {"libros": libros})


# Muestra un libro por su identificador
def detalle(request, libro_id):
    libro = (
        Libro.objects.using("mongodb")
        .select_related("editorial")
        .filter(pk=libro_id)
        .first()
    )

    if libro is None:
        return render(request, "libros/no_encontrado.html", status=404)

    return render(request, "libros/detalle.html", {"libro": libro})


# Muestra la informacion del autor
def autor(request):
    return render(request, "libros/autor.html")
