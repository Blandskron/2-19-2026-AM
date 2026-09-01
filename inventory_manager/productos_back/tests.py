import json

from django.test import TestCase
from django.urls import reverse

from productos.models import Producto


class ProductoBackApiTests(TestCase):
    def setUp(self):
        self.producto = Producto.objects.create(
            nombre='Notebook', descripcion='Equipo educativo', precio='900.00', stock=5
        )

    def test_list_returns_json(self):
        response = self.client.get(reverse('productos_back:product_list_back'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]['nombre'], 'Notebook')

    def test_create_accepts_json(self):
        response = self.client.post(
            reverse('productos_back:product_create_back'),
            data=json.dumps(
                {'nombre': 'Hub USB', 'descripcion': 'Cuatro puertos', 'precio': 15, 'stock': 6}
            ),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 201)
        self.assertTrue(Producto.objects.filter(nombre='Hub USB').exists())

    def test_patch_accepts_partial_json(self):
        response = self.client.patch(
            reverse('productos_back:product_update_back', args=[self.producto.pk]),
            data=json.dumps({'stock': 9}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 200)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock, 9)
        self.assertEqual(self.producto.nombre, 'Notebook')

    def test_invalid_json_returns_400(self):
        response = self.client.post(
            reverse('productos_back:product_create_back'),
            data='{',
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)

    def test_delete_removes_product(self):
        response = self.client.delete(
            reverse('productos_back:product_delete_back', args=[self.producto.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Producto.objects.filter(pk=self.producto.pk).exists())
