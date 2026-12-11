#!/bin/sh
# Raccourcis pour piloter les conteneurs. Le mode (dev/prod) est lu dans .env (ARRERA_ENV).
set -e
cd "$(dirname "$0")"

if [ ! -f .env ]; then
    echo "Fichier .env manquant. En dev : cp .env.dev.example .env  (puis l'adapter)" >&2
    exit 1
fi

MODE=$(sed -n 's/^ARRERA_ENV=//p' .env)
if [ "$MODE" = "dev" ]; then
    FILES="-f compose.yaml -f compose.dev.yaml"
else
    FILES="-f compose.yaml"
fi

compose() {
    # shellcheck disable=SC2086
    podman-compose $FILES "$@"
}

cmd="${1:-help}"
[ $# -gt 0 ] && shift

case "$cmd" in
    up)       compose up -d --build "$@" ;;
    down)     compose down "$@" ;;
    restart)  compose restart "$@" ;;
    build)    compose build "$@" ;;
    ps)       compose ps ;;
    logs)     compose logs -f "$@" ;;
    manage)   compose exec site python manage.py "$@" ;;
    shell)    compose exec site python manage.py shell ;;
    dbshell)  compose exec db sh -c 'psql -U "$POSTGRES_USER" "$POSTGRES_DB"' ;;
    docs)     compose up -d --build --no-deps site blue librairy ;;
    *)
        cat <<EOF
Usage : ./arrera.sh <commande>   (mode actuel : ${MODE:-?})

  up                Construit et démarre tous les conteneurs
  down              Arrête et supprime les conteneurs (les données restent)
  restart [svc]     Redémarre un ou tous les services
  build [svc]       Reconstruit les images
  ps                État des conteneurs
  logs [svc]        Journaux en continu
  manage <cmd>      Commande Django (ex. : manage createsuperuser)
  shell             Shell Django
  dbshell           Console PostgreSQL
  docs              Recompile les docs MkDocs (reconstruit site, blue et librairy)
EOF
        ;;
esac
