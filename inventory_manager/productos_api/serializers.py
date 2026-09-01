from rest_framework import serializers
from productos.models import Producto

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ('id', 'nombre', 'descripcion', 'precio', 'stock', 'fecha_creacion')
        read_only_fields = ('id', 'fecha_creacion')
