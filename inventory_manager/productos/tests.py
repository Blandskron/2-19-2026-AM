from decimal import Decimal

from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Producto


class ProductoModelTests(TestCase):
    def test_string_representation_uses_name(self):
        producto = Producto(nombre='Teclado', descripcion='Mecánico', precio=50, stock=4)
        self.assertEqual(str(producto), 'Teclado')

    def test_price_cannot_be_negative(self):
        producto = Producto(nombre='Error', descripcion='Precio inválido', precio=-1, stock=1)
        with self.assertRaises(ValidationError):
            producto.full_clean()

    def test_valid_product_can_be_saved(self):
        producto = Producto.objects.create(
            nombre='Monitor', descripcion='24 pulgadas', precio=Decimal('199.90'), stock=3
        )
        self.assertEqual(producto.stock, 3)
