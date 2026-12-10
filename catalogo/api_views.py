from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .models import Producto
from .serializers import ProductoSerializer


class ProductoListAPIView(ListCreateAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer


class ProductoDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
