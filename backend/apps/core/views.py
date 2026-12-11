from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render


def healthz(request):
    """Sonde de santé (compose / Quadlet) : l'app répond et la base est joignable."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
    except Exception:  # noqa: BLE001 — on veut juste un état ok / ko
        return JsonResponse({"status": "error", "database": "unreachable"}, status=503)
    return JsonResponse({"status": "ok"})


def robots_txt(request):
    return HttpResponse("User-agent: *\nAllow: /\n", content_type="text/plain")


def home(request):
    """Accueil d'arrera-software.fr."""
    return render(request, "core/home.html")


def placeholder(request):
    """Page provisoire, en attendant les vraies pages (après validation des maquettes)."""
    return render(request, "core/placeholder.html")
