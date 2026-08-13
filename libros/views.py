from django.shortcuts import render

from .models import Libro


def listado(request):
    libros = Libro.objects.select_related("editorial").all()
    return render(request, "libros/listado.html", {"libros": libros})


def detalle(request, libro_id):
    libro = Libro.objects.select_related("editorial").filter(id=libro_id).first()
    if libro is None:
        return render(request, "libros/no_encontrado.html", status=404)
    return render(request, "libros/detalle.html", {"libro": libro})


def autor(request):
    return render(request, "libros/autor.html")
