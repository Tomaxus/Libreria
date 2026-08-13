from django.db import models


class Editorial(models.Model):
    nombre = models.CharField(max_length=100)
    pais = models.CharField(max_length=100, verbose_name="País")

    class Meta:
        verbose_name = "Editorial"
        verbose_name_plural = "Editoriales"

    def __str__(self):
        return self.nombre


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    año = models.PositiveIntegerField(verbose_name="Año")
    paginas = models.PositiveIntegerField(verbose_name="Páginas")
    editorial = models.ForeignKey(
        Editorial, on_delete=models.CASCADE, related_name="libros"
    )

    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"
        ordering = ["año"]

    def __str__(self):
        return self.titulo

    @property
    def imagen(self):
        return f"libros/img/{self.id}.jpg"
