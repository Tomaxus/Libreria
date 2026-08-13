from django.core.management.base import BaseCommand

from libros.cargas.data import LIBROS
from libros.models import Editorial, Libro


class Command(BaseCommand):
    help = "Carga el catálogo inicial de libros de Paulo Coelho en la base de datos"

    def handle(self, *args, **options):
        creados = 0
        for datos in LIBROS:
            editorial, _ = Editorial.objects.get_or_create(
                nombre=datos["editorial"]["nombre"],
                pais=datos["editorial"]["pais"],
            )
            _, fue_creado = Libro.objects.update_or_create(
                id=datos["id"],
                defaults={
                    "titulo": datos["titulo"],
                    "año": datos["año"],
                    "paginas": datos["paginas"],
                    "editorial": editorial,
                },
            )
            creados += int(fue_creado)

        self.stdout.write(
            self.style.SUCCESS(
                f"Carga completada: {creados} libros nuevos, {len(LIBROS)} en total."
            )
        )
