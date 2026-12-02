from .views import healthz

HEALTHZ_PATH = "/api/healthz/"


class HealthCheckMiddleware:
    """Answer health checks before host validation and the HTTPS redirect.

    Render and the Docker HEALTHCHECK call the service by an internal address, which
    is not in ALLOWED_HOSTS and is plain HTTP.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path == HEALTHZ_PATH:
            return healthz(request)
        return self.get_response(request)
