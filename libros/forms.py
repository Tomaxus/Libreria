from django import forms

from .models import Libro


# Formulario para crear y editar libros
class LibroForm(forms.ModelForm):
    # Configuracion de los campos del formulario
    class Meta:
        model = Libro

        # Campos que aparecen en el formulario
        fields = [
            "titulo",
            "anio",
            "paginas",
            "imagen",
            "editorial"
        ]
