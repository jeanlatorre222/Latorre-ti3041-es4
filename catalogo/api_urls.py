from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .api_views import ProductoDetailAPIView, ProductoListAPIView


urlpatterns = [
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('productos/', ProductoListAPIView.as_view(), name='api-producto-list'),
    path(
        'productos/<int:pk>/',
        ProductoDetailAPIView.as_view(),
        name='api-producto-detail',
    ),
]
