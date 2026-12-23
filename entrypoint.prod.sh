#!/bin/bash
set -e

echo "Running database migrations..."
python -m flask db upgrade || echo "WARNING: Migration skipped"

if [ "${SEED_DEMO:-0}" = "1" ]; then
  echo "Running demo seed (SEED_DEMO=1)..."
  python scripts/seed_demo.py
fi

if [ "${SEED_SUPERADMIN:-0}" = "1" ]; then
  echo "Ensuring SUPER_ADMIN exists (SEED_SUPERADMIN=1)..."
  python scripts/seed_superadmin.py
fi

echo "Starting application with gunicorn..."
exec gunicorn --bind 0.0.0.0:5000 --workers 2 --timeout 120 run:app
