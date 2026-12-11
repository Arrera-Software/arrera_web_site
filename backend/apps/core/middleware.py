from django.conf import settings


class RobotsTagMiddleware:
    """Ajoute l'en-tête X-Robots-Tag (dev : « noindex, nofollow ») si ROBOTS_TAG est défini."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if settings.ROBOTS_TAG:
            response["X-Robots-Tag"] = settings.ROBOTS_TAG
        return response
