from django.urls import path

from . import views

urlpatterns = [
    path("catalogo/", views.listado, name="listado"),
    path("autor/", views.autor, name="autor"),
    path("<int:libro_id>/", views.detalle, name="detalle"),
]
