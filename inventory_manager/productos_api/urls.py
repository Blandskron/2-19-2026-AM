from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet

app_name = 'productos_api'

router = DefaultRouter()
router.register(r"productos", ProductoViewSet, basename="productos")

urlpatterns = router.urls
