# Arquitectura educativa

## Responsabilidades

`productos` contiene el dominio compartido: `Producto`, `ProductoForm`, su registro en admin, migraciones y comandos. Las otras apps no definen modelos propios; presentan el mismo dominio de tres maneras.

- `productos_front`: vistas basadas en funciones, URLs nombradas y templates. Enseña GET/POST, CSRF, validación y redirección.
- `productos_back`: vistas basadas en funciones que convierten JSON o formularios a datos de `ProductoForm`. Enseña explícitamente el trabajo que una biblioteca de APIs suele automatizar.
- `productos_api`: `ProductoSerializer`, router y `ModelViewSet`. Enseña la abstracción equivalente de DRF.
- `inventory_manager`: configuración global, URL raíz, WSGI y ASGI.

No hay una capa de servicios porque el CRUD actual no contiene lógica de negocio que justifique esa abstracción.

## Recorridos de una petición

### Formulario HTML

1. `productos_front/urls.py` selecciona una vista.
2. En GET, la vista construye un formulario vacío o ligado a un producto.
3. En POST, `ProductoForm.is_valid()` ejecuta validaciones.
4. `form.save()` persiste y la vista redirige al listado.
5. El template extiende `base.html` y genera enlaces con `{% url %}`.

### JSON manual

1. `productos_back/urls.py` selecciona una función.
2. `_request_data()` decodifica JSON, formularios o cuerpos PUT/PATCH.
3. `ProductoForm` reutiliza las reglas del modelo y del formulario.
4. La vista devuelve `JsonResponse` y un código HTTP explícito.
5. En PATCH se combinan los valores actuales con los campos recibidos.

### Django REST Framework

1. `DefaultRouter` genera las rutas REST.
2. `ProductoViewSet` elige la acción según método y URL.
3. `ProductoSerializer` valida y transforma datos.
4. DRF ejecuta la consulta y construye la respuesta.

## Dónde modificar

| Necesidad | Archivo principal |
| --- | --- |
| Campo o regla persistente | `productos/models.py` y una migración nueva |
| Validación exclusiva de formularios | `productos/forms.py` |
| Experiencia del admin | `productos/admin.py` |
| Pantalla HTML | `productos_front/views.py` y `templates/productos_front/` |
| Contrato JSON manual | `productos_back/views.py` |
| Contrato DRF | `productos_api/serializers.py` y `views.py` |
| Rutas globales | `inventory_manager/urls.py` |
| Entorno, idioma o base de datos | `inventory_manager/settings.py` |

## Decisiones y límites

- SQLite reduce requisitos y es suficiente para concurrencia educativa baja.
- Las APIs son públicas para simplificar las primeras prácticas; una evolución natural es agregar permisos.
- La exención CSRF de la API manual permite `curl` y clientes externos. No debe copiarse a formularios HTML ni presentarse como seguridad de producción.
- Docker usa `runserver`, útil para aprendizaje y recarga simple, no como servidor productivo.
- No se borran migraciones históricas; cualquier cambio de modelo requiere una nueva.
