from decimal import Decimal

from django.core.management.base import BaseCommand

from productos.models import Producto


SAMPLE_PRODUCTS = (
    {
        'nombre': 'Teclado mecánico',
        'defaults': {
            'descripcion': 'Teclado de ejemplo para practicar CRUD.',
            'precio': Decimal('59.90'),
            'stock': 12,
        },
    },
    {
        'nombre': 'Mouse inalámbrico',
        'defaults': {
            'descripcion': 'Mouse de ejemplo para explorar el inventario.',
            'precio': Decimal('24.50'),
            'stock': 20,
        },
    },
    {
        'nombre': 'Monitor 24 pulgadas',
        'defaults': {
            'descripcion': 'Monitor de ejemplo con panel IPS.',
            'precio': Decimal('189.99'),
            'stock': 5,
        },
    },
)


class Command(BaseCommand):
    help = 'Crea o actualiza productos educativos sin generar duplicados.'

    def handle(self, *args, **options):
        created_count = 0
        for product_data in SAMPLE_PRODUCTS:
            _, created = Producto.objects.update_or_create(**product_data)
            created_count += int(created)

        updated_count = len(SAMPLE_PRODUCTS) - created_count
        self.stdout.write(
            self.style.SUCCESS(
                f'Seed completado: {created_count} creados, {updated_count} actualizados.'
            )
        )
