from django.shortcuts import get_object_or_404, redirect, render

from .forms import LibroForm
from .models import Editorial, Libro


def listado(request):
    libros = Libro.objects.select_related("editorial").all()
    return render(request, "listado.html", {"libros": libros})


def detalle(request, libro_id):
    libro = (
        Libro.objects
        .select_related("editorial")
        .filter(pk=libro_id)
        .first()
    )

    if libro is None:
        return render(request, "no_encontrado.html", status=404)

    return render(request, "detalle.html", {"libro": libro})


def autor(request):
    return render(request, "autor.html")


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

    return render(request, "formulario.html", contexto)


def editar(request, libro_id):
    libro = get_object_or_404(Libro, pk=libro_id)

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

    return render(request, "formulario.html", contexto)


def eliminar(request, libro_id):
    libro = get_object_or_404(Libro, pk=libro_id)

    if request.method == "POST":
        libro.delete()
        return redirect("listado")

    return render(request, "eliminar.html", {"libro": libro})


def listado_editoriales(request):
    editoriales = Editorial.objects.order_by("nombre")

    return render(
        request,
        "editoriales_listado.html",
        {"editoriales": editoriales},
    )


def detalle_editorial(request, editorial_id):
    editorial = get_object_or_404(Editorial, pk=editorial_id)
    libros = editorial.libros.all()

    return render(
        request,
        "editoriales_detalle.html",
        {"editorial": editorial, "libros": libros},
    )
