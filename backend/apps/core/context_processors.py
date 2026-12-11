from django.conf import settings


def arrera(request):
    """Adresses des sites Arrera, pour la barre de navigation commune."""
    return {
        "arrera_site": settings.ARRERA_SITE,
        "SITE_URL": settings.SITE_URL,
        "BLUE_URL": settings.BLUE_URL,
        "LIBRAIRY_URL": settings.LIBRAIRY_URL,
        "STORAGE_URL": settings.STORAGE_URL,
    }
