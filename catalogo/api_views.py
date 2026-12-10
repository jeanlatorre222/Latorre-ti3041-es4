from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Producto
from .serializers import ProductoSerializer


class PublicReadAuthenticatedWrite(BasePermission):
    def has_permission(self, request, view):
        return (
            request.method in SAFE_METHODS
            or bool(request.user and request.user.is_authenticated)
        )


class ProductoListAPIView(ListCreateAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = (PublicReadAuthenticatedWrite,)


class ProductoDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = (PublicReadAuthenticatedWrite,)
