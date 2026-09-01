from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from productos.models import Producto


class ProductoViewSetTests(APITestCase):
    def setUp(self):
        self.producto = Producto.objects.create(
            nombre='Audífonos', descripcion='USB', precio='30.00', stock=7
        )

    def test_list_products(self):
        response = self.client.get(reverse('productos_api:productos-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]['nombre'], 'Audífonos')

    def test_create_validates_negative_stock(self):
        response = self.client.post(
            reverse('productos_api:productos-list'),
            {'nombre': 'Inválido', 'descripcion': 'Sin stock', 'precio': '10.00', 'stock': -1},
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_partial_update(self):
        response = self.client.patch(
            reverse('productos_api:productos-detail', args=[self.producto.pk]),
            {'stock': 12},
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock, 12)
