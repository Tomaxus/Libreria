from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField


# Guarda los datos de cada editorial
class Editorial(models.Model):
    # Identificador de la editorial
    id = ObjectIdAutoField(primary_key=True)

    # Nombre de la editorial
    nombre = models.CharField(max_length=100)

    # Pais donde trabaja la editorial
    pais = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


# Guarda los datos de cada libro
class Libro(models.Model):
    # Identificador del libro
    id = ObjectIdAutoField(primary_key=True)

    # Nombre del libro
    titulo = models.CharField(max_length=200)

    # Año en que fue publicado
    anio = models.PositiveIntegerField()

    # Numero de paginas del libro
    paginas = models.PositiveIntegerField()

    # Ubicacion de la portada
    imagen = models.CharField(max_length=200)

    # Editorial que publico el libro
    editorial = models.ForeignKey(
        Editorial,
        on_delete=models.CASCADE,
        related_name="libros",
    )

    def __str__(self):
        return self.titulo
