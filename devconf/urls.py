from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path('libros/', include('devconfsite.urls')),
    path('', RedirectView.as_view(url='libros/', permanent=False)),
]
