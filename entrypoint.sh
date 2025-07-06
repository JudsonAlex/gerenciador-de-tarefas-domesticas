#!/bin/bash
set -e

# Rodar migrações antes de iniciar o servidor
python manage.py migrate --noinput

# Inicia o servidor de desenvolvimento Django
exec python manage.py runserver 0.0.0.0:8000
