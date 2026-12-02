import hmac
import io
import logging
import os

from django.conf import settings
from django.core.management import call_command
from django.db import connection
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

logger = logging.getLogger(__name__)

# Scheduled jobs called by GitHub Actions cron (ADR-086): URL name -> management command.
JOBS = {
    "purge-deleted": "purge_deleted_users",
}


@require_GET
def healthz(request):
    """GET /api/healthz/ — liveness + database check for Render and uptime pings."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        db = "ok"
    except Exception:  # noqa: BLE001 - any DB failure means unhealthy
        logger.exception("healthz: database check failed")
        db = "error"
    body = {
        "status": "ok" if db == "ok" else "degraded",
        "db": db,
        "version": os.environ.get("RENDER_GIT_COMMIT", "dev")[:7],
    }
    return JsonResponse(body, status=200 if db == "ok" else 503)


def _job_token_valid(request):
    expected = settings.JOB_TOKEN
    header = request.headers.get("Authorization", "")
    supplied = header.removeprefix("Bearer ").strip()
    return bool(expected) and hmac.compare_digest(supplied.encode(), expected.encode())


@csrf_exempt
@require_POST
def run_job(request, name):
    """POST /api/internal/jobs/<name>/ — token-protected, idempotent jobs."""
    if not _job_token_valid(request):
        return JsonResponse({"detail": "Forbidden."}, status=403)
    command = JOBS.get(name)
    if command is None:
        return JsonResponse({"detail": "Unknown job."}, status=404)
    out = io.StringIO()
    call_command(command, stdout=out)
    logger.info("job %s finished: %s", name, out.getvalue().strip())
    return JsonResponse({"job": name, "output": out.getvalue().strip()})
