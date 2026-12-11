from django.conf import settings
from django.urls import translate_url
from django.utils.translation import get_language


def arrera(request):
    """Adresses des sites Arrera (barre commune) et liens vers l'autre langue."""
    current = get_language()
    other_languages = [
        {"code": code, "name": name, "url": translate_url(request.path, code)}
        for code, name in settings.LANGUAGES
        if code != current
    ]
    return {
        "arrera_site": settings.ARRERA_SITE,
        "SITE_URL": settings.SITE_URL,
        "BLUE_URL": settings.BLUE_URL,
        "LIBRAIRY_URL": settings.LIBRAIRY_URL,
        "STORAGE_URL": settings.STORAGE_URL,
        "other_languages": other_languages,
    }
