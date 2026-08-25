from django.shortcuts import render

from .data import LIBROS


def _con_imagen(libro):
    return {**libro, "imagen": f"libros/img/{libro['id']}.jpg"}


def listado(request):
    libros = [_con_imagen(l) for l in LIBROS]
    return render(request, "libros/listado.html", {"libros": libros})


def detalle(request, libro_id):
    libro = next((l for l in LIBROS if l["id"] == libro_id), None)
    if libro is None:
        return render(request, "libros/no_encontrado.html", status=404)
    return render(request, "libros/detalle.html", {"libro": _con_imagen(libro)})


def autor(request):
    return render(request, "libros/autor.html")
