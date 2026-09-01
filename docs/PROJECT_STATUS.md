# Estado del proyecto

## Estado actual

Laboratorio Django introductorio con un modelo `Producto` y tres CRUD: HTML, JSON manual y DRF. La ejecución local usa SQLite; Docker conserva la base en un volumen.

## Decisiones importantes

- Django idiomático con vistas funcionales para hacer visible el ciclo request/response.
- DRF se mantiene separado para facilitar la comparación.
- Dependencias fijadas, configuración sensible tomada del entorno y valores predeterminados solo educativos.
- Datos de muestra y superusuario mediante comandos idempotentes.

## Validación requerida

```bash
cd inventory_manager
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
```

Desde la raíz: `docker compose config` y, cuando el motor esté disponible, `docker compose build`.

## Pendientes intencionales

- agregar autenticación y permisos a las APIs;
- sustituir `runserver` y endurecer settings solo si se convierte en un despliegue real;
- incorporar paginación cuando el volumen de datos permita enseñarla con un caso concreto.

## Problemas conocidos

Las operaciones de escritura de las APIs son públicas por diseño educativo. Consulta `README.md` y `docs/ARCHITECTURE.md` antes de exponer el proyecto en una red.

## Últimas validaciones

El 31 de agosto de 2026 se ejecutaron correctamente `check`, `makemigrations --check --dry-run`, 15 tests, migraciones en una base temporal, dos ejecuciones del seed, dos ejecuciones del creador de superusuario y un smoke test HTTP. La configuración Compose fue parseada correctamente con el ejecutable disponible.

La construcción de la imagen quedó sin ejecutar: el cliente Docker 29.6.1 está instalado, pero el daemon de Docker Desktop no inició en el entorno de validación. Repetir `docker compose build` con el motor activo.

## Próximo paso recomendado

Implementar permisos de lectura pública y escritura autenticada en DRF, acompañados por pruebas de autorización.
