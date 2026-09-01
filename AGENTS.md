# Guía para agentes

## Proyecto

Laboratorio educativo Django que compara CRUD HTML, JSON manual y Django REST Framework sobre el modelo compartido `Producto`. Lee primero `README.md` y `docs/ARCHITECTURE.md`.

## Mapa rápido

- `inventory_manager/productos/`: dominio, formulario, admin, migraciones y comandos.
- `inventory_manager/productos_front/`: flujo HTML.
- `inventory_manager/productos_back/`: JSON manual.
- `inventory_manager/productos_api/`: DRF.
- `inventory_manager/inventory_manager/`: settings y rutas globales.
- `Dockerfile`, `compose.yaml`, `docker-entrypoint.sh`: entorno Docker educativo.

## Reglas de modificación

1. Mantener las tres interfaces y su valor comparativo.
2. Preferir Django explícito y proporcional al nivel introductorio.
3. No mover el modelo a las apps de presentación ni duplicar lógica de dominio.
4. No eliminar ni reescribir migraciones históricas; crear una nueva cuando corresponda.
5. No agregar dependencias, servicios o capas sin una necesidad comprobable.
6. No versionar `.env`, bases SQLite, logs, cachés o credenciales reales.
7. Mantener sincronizados README, arquitectura, endpoints y comandos.
8. Tratar `AllowAny`, `csrf_exempt` y `runserver` como decisiones educativas, no de producción.

## Comandos esenciales

Desde la raíz:

```bash
python -m pip install -r requirements.txt
cd inventory_manager
python manage.py migrate
python manage.py seed_products
python manage.py runserver
```

Docker se inicia desde la raíz con `docker compose up --build`.

## Validación mínima

Desde `inventory_manager/`:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

Además, valida `docker compose config` si se toca Docker. Agrega tests cercanos a la interfaz modificada y no declares éxito sin ejecutar los comandos disponibles.

## Archivos sensibles

`inventory_manager/inventory_manager/settings.py`, `.env.example`, `compose.yaml` y `docker-entrypoint.sh` controlan seguridad e inicialización. Los valores predeterminados son solo de desarrollo. Nunca reemplaces placeholders por secretos reales.

## Estado

Consulta `docs/PROJECT_STATUS.md` para decisiones, pendientes y próximo paso. Actualízalo si cambia el alcance funcional o una limitación conocida.
