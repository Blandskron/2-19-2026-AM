#!/bin/sh
set -e

python manage.py migrate --noinput
python manage.py create_demo_superuser

exec "$@"
