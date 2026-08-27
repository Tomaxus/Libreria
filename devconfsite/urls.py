from django.urls import path

from . import views

urlpatterns = [
    path("", views.listado, name="listado"),
    path("nuevo/", views.crear, name="crear"),
    path("autor/", views.autor, name="autor"),
    path("<str:libro_id>/", views.detalle, name="detalle"),
    path("<str:libro_id>/editar/", views.editar, name="editar"),
    path("<str:libro_id>/eliminar/", views.eliminar, name="eliminar"),
    path("editoriales/", views.listado_editoriales, name="listado_editoriales"),
    path("editoriales/<str:editorial_id>/", views.detalle_editorial, name="detalle_editorial"),
]
