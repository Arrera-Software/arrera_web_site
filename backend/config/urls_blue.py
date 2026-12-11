"""Routes de blue.arrera-software.fr (port 8001). Pas d'admin ici."""

from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path, re_path
from django.views.generic import RedirectView
from django.views.static import serve

from apps.blueos import views as blueos
from apps.core import views as core

urlpatterns = [
    path("healthz", core.healthz, name="healthz"),
    path("robots.txt", core.robots_txt, name="robots_txt"),
    path("i18n/", include("django.conf.urls.i18n")),
    # Fichiers uploadés (pas de serveur web devant Django pour s'en charger).
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
    # La doc MkDocs est servie sous /docs/ par WhiteNoise (config/wsgi.py).
    path("docs", RedirectView.as_view(url="/docs/", permanent=True)),
]

urlpatterns += i18n_patterns(
    path("", blueos.home, name="home"),
    prefix_default_language=True,
)
