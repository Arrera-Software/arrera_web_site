"""
Réglages Django d'Arrera Software.

Tout passe par des variables d'environnement (fichier `.env`, voir `.env.dev.example`
et `.env.prod.example`) : le même code tourne en dev et en prod.
"""

import os
from pathlib import Path
from urllib.parse import urlsplit

from django.core.exceptions import ImproperlyConfigured
from django.utils.translation import gettext_lazy as _

BASE_DIR = Path(__file__).resolve().parent.parent


# --------------------------------------------------------------------------- #
# Lecture de l'environnement
# --------------------------------------------------------------------------- #

def env(name, default=None, *, required=False):
    value = os.environ.get(name, default)
    if required and not value:
        raise ImproperlyConfigured(f"La variable d'environnement {name} est obligatoire.")
    return value


def env_bool(name, default=False):
    return env(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def env_list(name, default=""):
    return [item.strip() for item in env(name, default).split(",") if item.strip()]


def origin(url):
    """`https://exemple.fr/chemin` → `https://exemple.fr`."""
    parts = urlsplit(url)
    return f"{parts.scheme}://{parts.netloc}"


DEBUG = env_bool("DJANGO_DEBUG", False)

# Quel site ce processus sert : "main" (arrera-software.fr, port 8000) ou "blue"
# (blue.arrera-software.fr, port 8001). Même code et même image, lancés deux fois.
ARRERA_SITE = env("ARRERA_SITE", "main")
if ARRERA_SITE not in {"main", "blue"}:
    raise ImproperlyConfigured("ARRERA_SITE doit valoir « main » ou « blue ».")
SECRET_KEY = env("DJANGO_SECRET_KEY", "dev-insecure-key" if DEBUG else None, required=True)


# --------------------------------------------------------------------------- #
# Adresses des sites
# Dev : http://<ip>:8000 / :8001 / :8002 — Prod : les vrais domaines en HTTPS.
# --------------------------------------------------------------------------- #

SITE_URL = env("SITE_URL", "http://localhost:8000").rstrip("/")
BLUE_URL = env("BLUE_URL", "http://localhost:8001").rstrip("/")
LIBRAIRY_URL = env("LIBRAIRY_URL", "http://localhost:8002").rstrip("/")
STORAGE_URL = env("STORAGE_URL", "https://storage.arrera-software.fr").rstrip("/")

# Adresse publique de CE processus : chacun n'accepte que son propre domaine.
PUBLIC_URL = SITE_URL if ARRERA_SITE == "main" else BLUE_URL

ALLOWED_HOSTS = sorted(
    {urlsplit(PUBLIC_URL).hostname, *env_list("DJANGO_EXTRA_ALLOWED_HOSTS")}
    | ({"localhost", "127.0.0.1"} if DEBUG else set())
)
CSRF_TRUSTED_ORIGINS = [origin(PUBLIC_URL)]

# En prod, NPM Plus est devant : le schéma d'origine (https) arrive dans X-Forwarded-Proto.
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Cookies sécurisés dès que le site est servi en HTTPS (prod).
_HTTPS = SITE_URL.startswith("https://")
SESSION_COOKIE_SECURE = _HTTPS
CSRF_COOKIE_SECURE = _HTTPS
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"

# Redirection HTTP → HTTPS et HSTS : gérés par NPM Plus (options « Force SSL » et « HSTS »).
SILENCED_SYSTEM_CHECKS = ["security.W004", "security.W008"]


# --------------------------------------------------------------------------- #
# Applications
# --------------------------------------------------------------------------- #

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "whitenoise.runserver_nostatic",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
    # Arrera
    "apps.core",
    "apps.software",
    "apps.blueos",
    "apps.blog",
    "apps.contact",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "apps.core.middleware.RobotsTagMiddleware",
]

ROOT_URLCONF = "config.urls_site" if ARRERA_SITE == "main" else "config.urls_blue"

ADMIN_URL = env("DJANGO_ADMIN_URL", "admin/").strip("/") + "/"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.template.context_processors.i18n",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "apps.core.context_processors.arrera",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"


# --------------------------------------------------------------------------- #
# Base de données (PostgreSQL)
# --------------------------------------------------------------------------- #

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("POSTGRES_DB", "arrera"),
        "USER": env("POSTGRES_USER", "arrera"),
        "PASSWORD": env("POSTGRES_PASSWORD", ""),
        "HOST": env("POSTGRES_HOST", "db"),
        "PORT": env("POSTGRES_PORT", "5432"),
        "CONN_MAX_AGE": 60,
        "CONN_HEALTH_CHECKS": True,
    }
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 12}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# --------------------------------------------------------------------------- #
# Langues : français + anglais, URLs préfixées /fr/ et /en/
# --------------------------------------------------------------------------- #

LANGUAGE_CODE = "fr"
LANGUAGES = [
    ("fr", _("Français")),
    ("en", _("English")),
]
LOCALE_PATHS = [BASE_DIR / "locale"]
TIME_ZONE = "Europe/Paris"
USE_I18N = True
USE_TZ = True


# --------------------------------------------------------------------------- #
# Fichiers statiques (WhiteNoise), médias (Django) et docs MkDocs (WhiteNoise)
# --------------------------------------------------------------------------- #

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

# Fichiers uploadés (images d'articles…) : servis par Django lui-même (pas de serveur web devant).
MEDIA_URL = "media/"
MEDIA_ROOT = Path(env("DJANGO_MEDIA_ROOT", str(BASE_DIR / "media")))

# Docs MkDocs compilées dans l'image, servies sous /docs/ par WhiteNoise (voir config/wsgi.py) :
# <DOCS_ROOT>/logiciels sur le site principal, <DOCS_ROOT>/blueos sur Blue OS.
DOCS_ROOT = Path(env("DOCS_ROOT", "/srv/docs"))
DOCS_PROJECT = "logiciels" if ARRERA_SITE == "main" else "blueos"

# Dev : « noindex, nofollow » pour que le site de dev ne soit pas indexé. Prod : vide.
ROBOTS_TAG = env("ROBOTS_TAG", "")

STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {
        "BACKEND": (
            "django.contrib.staticfiles.storage.StaticFilesStorage"
            if DEBUG
            else "whitenoise.storage.CompressedManifestStaticFilesStorage"
        )
    },
}

DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024


# --------------------------------------------------------------------------- #
# E-mails : serveur mail Arrera, SMTP authentifié (dev et prod, avec des comptes différents).
# Sans EMAIL_HOST, les e-mails sont seulement affichés dans les journaux (`./arrera.sh logs site`).
# --------------------------------------------------------------------------- #

EMAIL_HOST = env("EMAIL_HOST", "")
EMAIL_BACKEND = env(
    "EMAIL_BACKEND",
    "django.core.mail.backends.smtp.EmailBackend" if EMAIL_HOST else "django.core.mail.backends.console.EmailBackend",
)
EMAIL_PORT = int(env("EMAIL_PORT", "587"))
EMAIL_HOST_USER = env("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = env_bool("EMAIL_USE_TLS", False)
EMAIL_USE_SSL = env_bool("EMAIL_USE_SSL", False)
EMAIL_TIMEOUT = 10
DEFAULT_FROM_EMAIL = env("DEFAULT_FROM_EMAIL", "Arrera Software <noreply@arrera-software.fr>")
SERVER_EMAIL = DEFAULT_FROM_EMAIL
CONTACT_EMAIL = env("CONTACT_EMAIL", "contact@arrera-software.fr")


# --------------------------------------------------------------------------- #
# Services externes
# --------------------------------------------------------------------------- #

GITHUB_TOKEN = env("GITHUB_TOKEN", "")


# --------------------------------------------------------------------------- #
# Journaux : tout sur la sortie standard (lu par `podman logs`)
# --------------------------------------------------------------------------- #

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "simple": {"format": "[{asctime}] {levelname} {name}: {message}", "style": "{"},
    },
    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "simple"},
    },
    "root": {"handlers": ["console"], "level": env("DJANGO_LOG_LEVEL", "INFO")},
}
