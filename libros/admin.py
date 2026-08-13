from django.contrib import admin

from .models import Editorial, Libro


@admin.register(Editorial)
class EditorialAdmin(admin.ModelAdmin):
    list_display = ("nombre", "pais")
    search_fields = ("nombre",)


@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "año", "paginas", "editorial")
    list_filter = ("editorial", "año")
    search_fields = ("titulo",)
