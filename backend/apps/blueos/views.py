import re
from pathlib import Path

from django.conf import settings
from django.shortcuts import render

# Captures des bureaux : il suffit de déposer les images dans ce dossier
# (voir static/img/blueos/bureaux/LISEZMOI.txt).
DESKTOPS_DIR = "img/blueos/bureaux"
IMAGE_EXTENSIONS = {".webp", ".png", ".jpg", ".jpeg", ".avif"}

# Dispositions de bureau de Blue OS : affichées en cadres vides tant que
# le dossier ne contient aucune capture.
DESKTOP_LAYOUTS = ["Default", "Windows Style", "NextStep Style"]


def desktop_screenshots():
    """Images du dossier des bureaux, triées par nom de fichier.

    Le nom affiché vient du nom de fichier, sans le numéro d'ordre ni l'extension :
    « 2-KDE-Plasma.webp » donne « KDE Plasma ».
    """
    folder = Path(settings.STATICFILES_DIRS[0]) / DESKTOPS_DIR
    if not folder.is_dir():
        return []
    desktops = []
    for path in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
        if path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        name = re.sub(r"^\d+[\s._-]*", "", path.stem)
        name = re.sub(r"[-_]+", " ", name).strip() or path.stem
        desktops.append({"name": name[:1].upper() + name[1:], "path": f"{DESKTOPS_DIR}/{path.name}"})
    return desktops


def home(request):
    """Accueil de blue.arrera-software.fr."""
    return render(request, "blueos/home.html", {
        "desktops": desktop_screenshots(),
        "layouts": DESKTOP_LAYOUTS,
    })
