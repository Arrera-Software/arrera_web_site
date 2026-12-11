"""Routes de arrera-software.fr (port 8000)."""

from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.generic import RedirectView
from django.views.static import serve

from apps.core import views as core

urlpatterns = [
    path("healthz", core.healthz, name="healthz"),
    path("robots.txt", core.robots_txt, name="robots_txt"),
    path("i18n/", include("django.conf.urls.i18n")),
    # Fichiers uploadés (pas de serveur web devant Django pour s'en charger).
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
    # La doc MkDocs est servie sous /docs/ par WhiteNoise (config/wsgi.py).
    path("docs", RedirectView.as_view(url="/docs/", permanent=True)),
    # Back office unique (site principal + Blue OS). URL réglable par DJANGO_ADMIN_URL.
    path(settings.ADMIN_URL, admin.site.urls),
]

urlpatterns += i18n_patterns(
    path("", core.placeholder, name="home"),
    prefix_default_language=True,
)

admin.site.site_header = "Arrera Software"
admin.site.site_title = "Arrera Software — Administration"
