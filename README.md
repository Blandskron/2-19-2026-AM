# Django Inventory Manager

Proyecto educativo que implementa el mismo inventario de productos mediante tres interfaces. Su objetivo es comparar el flujo HTML tradicional de Django, una API JSON construida con Django puro y una API equivalente con Django REST Framework (DRF).

## Qué aprenderás

- cómo una URL dirige una petición hacia una vista;
- cómo `ModelForm` valida y guarda un modelo;
- cómo funcionan plantillas, herencia, CSRF y el patrón POST/redirect/GET;
- cómo crear respuestas JSON manuales y procesar `POST`, `PUT`, `PATCH` y `DELETE`;
- qué automatiza un `ModelViewSet` de DRF;
- cómo explorar modelos en Django Admin y probar cada interfaz;
- cómo ejecutar Django localmente o en Docker.

## Funcionalidades

- CRUD web en `/front/products/`;
- CRUD JSON manual bajo `/back/products/`;
- CRUD de DRF y API navegable en `/api/productos/`;
- administración de productos en `/admin/`;
- carga idempotente de tres productos de ejemplo;
- creación opcional de un superusuario educativo al iniciar Docker.

## Tecnologías y requisitos

- Python 3.10 o superior (Docker utiliza Python 3.12);
- Django 5.2.17;
- Django REST Framework 3.18.0;
- SQLite;
- Docker con Compose, opcional;
- Git.

Las versiones de Python están respaldadas por la versión fijada de Django. No se requieren PostgreSQL, Redis ni un frontend JavaScript.

## Instalación local

```bash
git clone https://github.com/Blandskron/views-front-back-api-django.git
cd views-front-back-api-django
python -m venv .venv
```

Activa el entorno en Linux o macOS:

```bash
source .venv/bin/activate
```

En PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instala y prepara la base de datos:

```bash
python -m pip install -r requirements.txt
cd inventory_manager
python manage.py migrate
python manage.py seed_products
```

Crea un administrador interactivo y arranca el servidor:

```bash
python manage.py createsuperuser
python manage.py runserver
```

Abre <http://127.0.0.1:8000/>. La raíz redirige al listado de productos y el admin está en <http://127.0.0.1:8000/admin/>.

## Variables de entorno

El proyecto tiene valores predeterminados aptos solo para desarrollo. Copia `.env.example` a `.env` si usarás Docker y cambia al menos la contraseña:

```bash
cp .env.example .env
```

En PowerShell:

```powershell
Copy-Item .env.example .env
```

| Variable | Uso |
| --- | --- |
| `DEBUG` | Activa información de depuración; debe ser `False` en producción. |
| `SECRET_KEY` | Firma criptográfica de Django; el valor del ejemplo no es un secreto real. |
| `ALLOWED_HOSTS` | Hosts separados por coma. |
| `SQLITE_PATH` | Ruta opcional de SQLite; Compose la configura en un volumen. |
| `DJANGO_SUPERUSER_*` | Credenciales que consume `create_demo_superuser`. |

La aplicación lee estas variables directamente desde el entorno; la ejecución local no carga `.env` automáticamente. Compose sí interpola el archivo `.env` cuando existe.

## Docker

Desde la raíz del repositorio:

```bash
docker compose up --build
```

El contenedor ejecuta migraciones y crea el superusuario configurado antes de iniciar Django. Con los valores predeterminados educativos el usuario es `admin` y la contraseña es `change-me`; cámbiala en `.env`. La base SQLite persiste en el volumen `django_data`.

Carga datos y detén los servicios con:

```bash
docker compose exec web python manage.py seed_products
docker compose down
```

Para reiniciar también los datos locales de Docker (acción destructiva):

```bash
docker compose down --volumes
```

El servidor de desarrollo de Django es apropiado para esta práctica, no para producción.

## Endpoints

| Interfaz | Método y ruta | Propósito |
| --- | --- | --- |
| HTML | `GET /front/products/` | Listar productos. |
| HTML | `GET/POST /front/products/create/` | Mostrar y procesar el formulario. |
| HTML | `GET/POST /front/products/edit/<id>/` | Editar un producto. |
| HTML | `GET/POST /front/products/delete/<id>/` | Confirmar y eliminar. |
| JSON manual | `GET /back/products/` | Listar. |
| JSON manual | `GET /back/products/<id>/` | Ver detalle. |
| JSON manual | `POST /back/products/create/` | Crear con JSON o formulario. |
| JSON manual | `PUT/PATCH/POST /back/products/<id>/update/` | Actualizar; `PATCH` admite campos parciales. |
| JSON manual | `DELETE/POST /back/products/<id>/delete/` | Eliminar. |
| DRF | `/api/productos/` y `/api/productos/<id>/` | CRUD REST estándar y API navegable. |

Ejemplo manual:

```bash
curl -X POST http://127.0.0.1:8000/back/products/create/ \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Cable USB-C","descripcion":"Un metro","precio":"8.90","stock":10}'
```

Las dos APIs permiten acceso anónimo y la API manual exime CSRF en sus operaciones de escritura para facilitar clientes externos. Es una decisión educativa de desarrollo, no una política adecuada para una aplicación pública.

## Flujo educativo

```text
Navegador → URL → view funcional → ProductoForm/Producto → template → HTML
Cliente   → URL → view funcional → ProductoForm/Producto → JsonResponse
Cliente   → router DRF → ModelViewSet → serializer/modelo → Response JSON
```

Las tres rutas comparten el modelo `Producto`; modificar datos desde una interfaz se refleja en las demás.

## Estructura

```text
.
├── inventory_manager/
│   ├── inventory_manager/   # settings y URL raíz
│   ├── productos/           # modelo, formulario, admin y comandos
│   ├── productos_front/     # CRUD HTML con vistas funcionales
│   ├── productos_back/      # API JSON manual
│   ├── productos_api/       # serializer, router y ViewSet de DRF
│   ├── static/              # CSS compartido
│   ├── templates/           # base y pantallas HTML
│   └── manage.py
├── docs/                    # arquitectura, resolución de problemas y estado
├── Dockerfile
├── compose.yaml
├── docker-entrypoint.sh
├── requirements.txt
└── AGENTS.md
```

Consulta [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) para saber dónde cambiar cada comportamiento.

## Tests y verificaciones

Ejecuta desde `inventory_manager/`:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

Desde la raíz también puedes validar Compose:

```bash
docker compose config
```

Los tests cubren validaciones del modelo, navegación y creación HTML, procesamiento JSON manual y el ViewSet de DRF.

## Próximos pasos

Después de comprender las tres interfaces, agrega autenticación y permisos a las APIs, escribe una prueba de autorización y compara el manejo de errores manual con el de DRF. Consulta [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) si algo no arranca.
