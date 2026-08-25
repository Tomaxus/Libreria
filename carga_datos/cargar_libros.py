"""
Script independiente para cargar el catalogo de libros en MongoDB.
No es parte de la app libros ni de manage.py: se ejecuta directamente con:

    python carga_datos/cargar_libros.py
"""

import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
sys.path.insert(0, str(Path(__file__).resolve().parent))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "biblioteca_coelho.settings")

import django  # noqa: E402

django.setup()

from datos_libros import LIBROS  # noqa: E402
from libros.models import Editorial, Libro  # noqa: E402


def cargar():
    Libro.objects.using("mongodb").all().delete()
    Editorial.objects.using("mongodb").all().delete()

    editoriales = {}
    creados = 0
    for libro in LIBROS:
        datos_editorial = libro["editorial"]
        clave = (datos_editorial["nombre"], datos_editorial["pais"])
        editorial = editoriales.get(clave)
        if editorial is None:
            editorial, _ = Editorial.objects.using("mongodb").get_or_create(
                nombre=datos_editorial["nombre"],
                pais=datos_editorial["pais"],
            )
            editoriales[clave] = editorial

        Libro.objects.using("mongodb").create(
            titulo=libro["titulo"],
            anio=libro["año"],
            paginas=libro["paginas"],
            imagen=f"libros/img/{libro['id']}.jpg",
            editorial=editorial,
        )
        creados += 1

    print(f"Cargados {creados} libros y {len(editoriales)} editoriales en MongoDB")


if __name__ == "__main__":
    cargar()
