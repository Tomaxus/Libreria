from django.shortcuts import get_object_or_404, redirect, render

from .forms import LibroForm
from .models import Libro


# Muestra todos los libros del catalogo
def listado(request):
    libros = (
        Libro.objects.using("mongodb")
        .select_related("editorial")
        .all()
    )

    return render(request, "libros/listado.html", {"libros": libros})


# Muestra los detalles completos de un libro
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


# Muestra la pagina de informacion sobre Paulo Coelho
def autor(request):
    return render(request, "libros/autor.html")


# Crea un libro nuevo en la base de datos
def crear(request):
    if request.method == "POST":
        formulario = LibroForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect("listado")
    else:
        formulario = LibroForm()

    contexto = {
        "formulario": formulario,
        "titulo_pagina": "Nuevo libro"
    }

    return render(request, "libros/formulario.html", contexto)


# Modifica los datos de un libro existente
def editar(request, libro_id):
    libro = get_object_or_404(
        Libro.objects.using("mongodb"),
        pk=libro_id
    )

    if request.method == "POST":
        formulario = LibroForm(request.POST, instance=libro)
        if formulario.is_valid():
            formulario.save()
            return redirect("detalle", libro_id=libro.pk)
    else:
        formulario = LibroForm(instance=libro)

    contexto = {
        "formulario": formulario,
        "titulo_pagina": "Editar libro"
    }

    return render(request, "libros/formulario.html", contexto)


# Elimina un libro de la base de datos
def eliminar(request, libro_id):
    libro = get_object_or_404(
        Libro.objects.using("mongodb"),
        pk=libro_id
    )

    if request.method == "POST":
        libro.delete()
        return redirect("listado")

    return render(request, "libros/eliminar.html", {"libro": libro})
