from django.urls import path

from . import views


# Rutas principales de la aplicacion de libros
urlpatterns = [
    # Muestra el catalogo completo de libros
    path("", views.listado, name="listado"),

    # Formulario para crear un libro nuevo
    path("nuevo/", views.crear, name="crear"),

    # Pagina con informacion del autor
    path("autor/", views.autor, name="autor"),

    # Muestra los detalles de un libro especifico
    path("<str:libro_id>/", views.detalle, name="detalle"),

    # Formulario para editar un libro existente
    path("<str:libro_id>/editar/", views.editar, name="editar"),

    # Pagina de confirmacion para eliminar un libro
    path("<str:libro_id>/eliminar/", views.eliminar, name="eliminar"),
]
