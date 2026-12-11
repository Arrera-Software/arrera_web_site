"""
Point d'entrée WSGI (Gunicorn en prod, et aussi `runserver` en dev via WSGI_APPLICATION).

La doc MkDocs du site est servie sous /docs/ par WhiteNoise, avant Django :
  - site principal → <DOCS_ROOT>/logiciels
  - Blue OS        → <DOCS_ROOT>/blueos
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

django_app = get_wsgi_application()

from django.conf import settings  # noqa: E402 — après l'initialisation de Django
from whitenoise import WhiteNoise  # noqa: E402


def _robots_header(headers, path, url):
    if settings.ROBOTS_TAG:
        headers["X-Robots-Tag"] = settings.ROBOTS_TAG


application = WhiteNoise(
    django_app,
    index_file=True,                 # /docs/ → /docs/index.html
    autorefresh=settings.DEBUG,      # en dev : docs recompilées prises en compte sans redémarrer
    add_headers_function=_robots_header,
)

docs_dir = settings.DOCS_ROOT / settings.DOCS_PROJECT
if docs_dir.is_dir():
    application.add_files(str(docs_dir), prefix="docs/")
