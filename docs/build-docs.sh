#!/bin/sh
# Compile des projets MkDocs : build-docs.sh <dossier docs> <sortie> <projet>...
# Chaque projet va dans <sortie>/<projet>. Sans mkdocs.yml, une page « En construction » est générée.
set -e

SRC="$1"
OUT="$2"
shift 2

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
