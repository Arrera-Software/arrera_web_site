#!/bin/sh
# Démarrage du conteneur app : attente de PostgreSQL, migrations, fichiers statiques.
set -e

echo "› Attente de PostgreSQL (${POSTGRES_HOST:-db}:${POSTGRES_PORT:-5432})…"
python - <<'EOF'
import os, sys, time
import psycopg

params = dict(
    host=os.environ.get("POSTGRES_HOST", "db"),
    port=os.environ.get("POSTGRES_PORT", "5432"),
    dbname=os.environ.get("POSTGRES_DB", "arrera"),
    user=os.environ.get("POSTGRES_USER", "arrera"),
    password=os.environ.get("POSTGRES_PASSWORD", ""),
    connect_timeout=3,
)
for attempt in range(30):
    try:
        psycopg.connect(**params).close()
        sys.exit(0)
    except psycopg.OperationalError:
        time.sleep(2)
print("PostgreSQL injoignable après 60 s.", file=sys.stderr)
sys.exit(1)
EOF

if [ "${DJANGO_MIGRATE_ON_START:-1}" = "1" ]; then
    echo "› Migrations…"
    python manage.py migrate --noinput
fi

if [ "${DJANGO_DEBUG:-0}" != "1" ] && [ "${DJANGO_DEBUG:-false}" != "true" ]; then
    echo "› Fichiers statiques…"
    python manage.py collectstatic --noinput --verbosity 0
fi

if [ -d locale ] && find locale -name '*.po' | grep -q .; then
    python manage.py compilemessages --verbosity 0
fi

exec "$@"
