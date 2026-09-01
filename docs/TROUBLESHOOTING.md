# Resolución de problemas

## `python` no se reconoce

**Síntoma:** la terminal indica que `python` no existe.

**Causa probable:** Python no está instalado o no está en `PATH`.

**Solución:** instala Python 3.10 o superior, abre otra terminal y comprueba `python --version`. En Windows también prueba `py --version`.

## `ModuleNotFoundError: No module named 'django'`

**Causa probable:** el entorno virtual no está activo o faltan dependencias.

**Solución:** activa `.venv` y ejecuta `python -m pip install -r requirements.txt` desde la raíz.

## `no such table` o migraciones pendientes

**Causa probable:** SQLite todavía no tiene el esquema.

**Solución:** entra en `inventory_manager/` y ejecuta `python manage.py migrate`.

## El puerto 8000 está ocupado

**Síntoma:** `runserver` o Docker no puede enlazar el puerto.

**Solución:** detén el proceso anterior o usa `python manage.py runserver 8001`. Con Docker cambia el puerto izquierdo de `8000:8000` en `compose.yaml`.

## No puedo entrar al admin

En local ejecuta `python manage.py createsuperuser`. En Docker revisa las variables `DJANGO_SUPERUSER_*`, reinicia con `docker compose up` y busca el mensaje del comando. Si el usuario ya existía, el comando no cambia su contraseña; usa `python manage.py changepassword <usuario>`.

## Docker Compose no está disponible

**Síntoma:** `docker compose` devuelve "unknown command".

**Causa probable:** falta el plugin Compose aunque exista el cliente Docker.

**Solución:** instala o habilita Docker Compose y verifica `docker compose version`. En Docker Desktop, confirma que la aplicación y el motor estén iniciados.

## Quiero reiniciar los datos

Localmente elimina `inventory_manager/db.sqlite3` solo si no necesitas sus datos y vuelve a ejecutar `migrate`. En Docker, `docker compose down --volumes` elimina el volumen SQLite; confirma antes porque no es recuperable desde el proyecto.

## Un `PATCH` manual devuelve errores

Envía un objeto JSON y `Content-Type: application/json`. Por ejemplo: `{"stock": 4}`. Los valores negativos para precio o stock son inválidos.
