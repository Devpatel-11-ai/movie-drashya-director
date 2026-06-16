#!/usr/bin/env sh
set -e
python scripts/wait_for_db.py || true
python manage.py migrate --noinput
python manage.py collectstatic --noinput || true
exec "$@"
