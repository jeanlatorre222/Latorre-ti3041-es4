from rest_framework import serializers

from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ('id', 'nombre', 'categoria', 'precio', 'stock', 'imagen')
        extra_kwargs = {
            'precio': {'min_value': 0},
            'stock': {'min_value': 0},
        }
