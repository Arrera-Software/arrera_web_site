#!/bin/sh
# Compile des projets MkDocs : build-docs.sh <dossier docs> <sortie> <projet>...
# Chaque projet va dans <sortie>/<projet>. Sans mkdocs.yml, une page « En construction » est générée.
set -e

SRC="$1"
OUT="$2"
shift 2

# Fichiers partagés avec Django (barre commune, grille, logo) : copiés dans le
# thème commun, pour n'avoir qu'une seule source (backend/static).
STATIC="${ARRERA_STATIC:-$SRC/../backend/static}"
SHARED="$SRC/theme/overrides/assets/arrera-commun"
if [ -d "$STATIC" ]; then
    mkdir -p "$SHARED"
    cp "$STATIC/css/arrera-commun.css" "$STATIC/js/grid.js" "$SHARED/"
    if [ -f "$STATIC/img/logo-arrera.webp" ]; then
        cp "$STATIC/img/logo-arrera.webp" "$SHARED/"
    else
        echo "› logo-arrera.webp absent de $STATIC/img : la barre n'aura pas de logo"
    fi
else
    echo "› $STATIC introuvable : thème commun sans barre ni grille" >&2
fi

for project in "$@"; do
    mkdir -p "$OUT/$project"
    if [ -f "$SRC/$project/mkdocs.yml" ]; then
        echo "› MkDocs : $project"
        mkdocs build --strict -f "$SRC/$project/mkdocs.yml" -d "$OUT/$project"
    else
        echo "› MkDocs : $project absent, page d'attente"
        cat > "$OUT/$project/index.html" <<HTML
<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Documentation $project</title></head>
<body><h1>Documentation « $project »</h1><p>En construction.</p></body></html>
HTML
    fi
done
