from django.urls import path

from . import views

urlpatterns = [
    # Catalogo de libros
    path("", views.listado, name="listado"),

    # Informacion del autor
    path("autor/", views.autor, name="autor"),

    # Detalle de un libro
    path("<str:libro_id>/", views.detalle, name="detalle"),
]
