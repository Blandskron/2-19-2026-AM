# Django Inventory Manager - Views, Front, Back & API

Este es un **proyecto educativo** enfocado en demostrar y comparar múltiples formas de construir y exponer operaciones CRUD (Crear, Leer, Actualizar, Eliminar) utilizando Django. 

El sistema simula un administrador de inventarios (`inventory_manager`) para gestionar una base de datos de **Productos**, implementando la lógica del lado del servidor de dos maneras distintas para fines de aprendizaje.

## 🚀 Enfoques del Proyecto

El código expone los datos de los productos utilizando dos arquitecturas diferentes dentro del mismo proyecto:

### 1. Django REST Framework (`productos_api`)
Este enfoque utiliza la librería estándar de la industria, **Django REST Framework (DRF)**.
- **Implementación:** Hace uso de `viewsets.ModelViewSet`.
- **Ventajas:** Con unas pocas líneas de código genera un CRUD completo, robusto y auto-documentado.
- **Serialización:** Utiliza `ProductoSerializer` para transformar los objetos a JSON.

### 2. Vistas Nativas de Django / JSON Backend (`productos_back`)
Este enfoque demuestra cómo construir una API "desde cero" sin usar librerías externas para APIs, empleando únicamente las herramientas base de Django.
- **Implementación:** Vistas basadas en funciones (Function-Based Views) decoradas con restricciones de métodos HTTP (`@require_http_methods`) y manejo de CSRF (`@csrf_exempt`).
- **Ventajas:** Excelente para entender qué sucede bajo el capó de un request HTTP y cómo Django maneja los datos.
- **Serialización y Validación:** Transforma modelos a diccionarios con `model_to_dict` y valida entradas usando el clásico `ProductoForm`.

---

## 📡 Endpoints (Rutas de la API)

### API REST Framework (`/api/productos/`)
Generados automáticamente por el `ModelViewSet`. Los resultados se devuelven ordenados por el ID de forma descendente.

| Método   | Ruta / Endpoint             | Acción |
| :---     | :---                        | :--- |
| **GET**  | `/api/productos/`           | Listar todos los productos |
| **POST** | `/api/productos/`           | Crear un nuevo producto |
| **GET**  | `/api/productos/{id}/`      | Obtener detalles de un producto específico |
| **PUT**  | `/api/productos/{id}/`      | Actualizar completamente un producto |
| **PATCH**| `/api/productos/{id}/`      | Actualizar parcialmente un producto |
| **DELETE**| `/api/productos/{id}/`     | Eliminar un producto |

### API Back Funcional (Manual)
Manejados individualmente en `productos_back/views.py`.

| Método | Acción | Función que lo maneja |
| :--- | :--- | :--- |
| **GET** | Listar productos (`values()`) | `product_list_api` |
| **GET** | Detalle de un producto | `product_detail_api` |
| **POST** | Crear producto (`ProductoForm`) | `product_create_api` |
| **PUT/PATCH/POST** | Actualizar producto | `product_update_api` |
| **DELETE/POST** | Eliminar producto | `product_delete_api` |

---

## 🛠️ Tecnologías Utilizadas
- **Python**
- **Django** (Core, Forms, JsonResponse, model_to_dict)
- **Django REST Framework (DRF)**

## ⚙️ Notas de Desarrollo
- La API de DRF actualmente está configurada con `permission_classes = [AllowAny]`, lo que permite acceso público sin autenticación (ideal para pruebas y desarrollo frontal).
- Las vistas manuales usan el decorador `@csrf_exempt` en operaciones de escritura (POST, PUT) para facilitar las pruebas con clientes externos (como Postman o un frontend en React/Vue) sin lidiar con los tokens CSRF por ahora.
