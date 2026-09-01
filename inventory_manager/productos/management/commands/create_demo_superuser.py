import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Crea el superusuario educativo definido por variables de entorno.'

    def handle(self, *args, **options):
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME')
        email = os.environ.get('DJANGO_SUPERUSER_EMAIL', '')
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')

        if not username and not password:
            self.stdout.write('Superusuario omitido: variables educativas no configuradas.')
            return
        if not username or not password:
            raise CommandError(
                'DJANGO_SUPERUSER_USERNAME y DJANGO_SUPERUSER_PASSWORD deben definirse juntas.'
            )

        user_model = get_user_model()
        user, created = user_model.objects.get_or_create(
            username=username,
            defaults={'email': email, 'is_staff': True, 'is_superuser': True},
        )
        if created:
            user.set_password(password)
            user.save(update_fields=['password'])
            self.stdout.write(self.style.SUCCESS(f'Superusuario "{username}" creado.'))
            return

        self.stdout.write(f'Superusuario "{username}" ya existe; no se modificó.')
