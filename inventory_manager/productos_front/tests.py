from django.test import TestCase
from django.urls import reverse

from productos.models import Producto


class ProductoFrontTests(TestCase):
    def setUp(self):
        self.producto = Producto.objects.create(
            nombre='Mouse', descripcion='Inalámbrico', precio='25.00', stock=8
        )

    def test_root_redirects_to_product_list(self):
        response = self.client.get('/')
        self.assertRedirects(response, reverse('productos_front:product_list'))

    def test_list_displays_products(self):
        response = self.client.get(reverse('productos_front:product_list'))
        self.assertContains(response, 'Mouse')

    def test_create_product(self):
        response = self.client.post(
            reverse('productos_front:product_create'),
            {'nombre': 'Webcam', 'descripcion': 'HD', 'precio': '40.00', 'stock': 2},
        )
        self.assertRedirects(response, reverse('productos_front:product_list'))
        self.assertTrue(Producto.objects.filter(nombre='Webcam').exists())

    def test_delete_confirmation_uses_real_field_name(self):
        response = self.client.get(
            reverse('productos_front:product_delete', args=[self.producto.pk])
        )
        self.assertContains(response, 'Mouse')
