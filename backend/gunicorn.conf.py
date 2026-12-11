"""Réglages Gunicorn (prod). Surchargeables par variables d'environnement."""

import os

bind = "0.0.0.0:8000"
workers = int(os.environ.get("GUNICORN_WORKERS", "3"))
threads = int(os.environ.get("GUNICORN_THREADS", "2"))
timeout = int(os.environ.get("GUNICORN_TIMEOUT", "60"))
accesslog = "-"
errorlog = "-"
# En-têtes X-Forwarded-* acceptés (envoyés par NPM Plus). En prod, le port n'est publié
# que sur 127.0.0.1 : seul NPM Plus peut joindre ce conteneur.
forwarded_allow_ips = "*"
