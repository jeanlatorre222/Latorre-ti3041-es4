from django.urls import path

from .api_views import ProductoDetailAPIView, ProductoListAPIView


urlpatterns = [
    path('productos/', ProductoListAPIView.as_view(), name='api-producto-list'),
    path(
        'productos/<int:pk>/',
        ProductoDetailAPIView.as_view(),
        name='api-producto-detail',
    ),
]
