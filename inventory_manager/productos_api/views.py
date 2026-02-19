from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from productos.models import Producto
from .serializers import ProductoSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    """
    CRUD completo:
    - GET    /api/productos/          (list)
    - POST   /api/productos/          (create)
    - GET    /api/productos/{id}/     (retrieve)
    - PUT    /api/productos/{id}/     (update)
    - PATCH  /api/productos/{id}/     (partial_update)
    - DELETE /api/productos/{id}/     (destroy)
    """
    queryset = Producto.objects.all().order_by("-id")
    serializer_class = ProductoSerializer
    permission_classes = [AllowAny]