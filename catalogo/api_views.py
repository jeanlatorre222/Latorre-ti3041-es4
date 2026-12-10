from rest_framework.generics import ListAPIView, RetrieveAPIView

from .models import Producto
from .serializers import ProductoSerializer


class ProductoListAPIView(ListAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer


class ProductoDetailAPIView(RetrieveAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
