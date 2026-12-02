from datetime import timedelta
from unittest import mock

import pytest
from django.contrib.auth import get_user_model
from django.db.utils import OperationalError
from django.urls import reverse
from django.utils import timezone

pytestmark = pytest.mark.django_db


def test_healthz_ok(client):
    res = client.get(reverse("healthz"))
    assert res.status_code == 200
    assert res.json()["status"] == "ok"
    assert res.json()["db"] == "ok"


def test_healthz_reports_db_failure(client):
    with mock.patch("core.views.connection.cursor", side_effect=OperationalError("down")):
        res = client.get(reverse("healthz"))
    assert res.status_code == 503
    assert res.json()["db"] == "error"


def test_healthz_ignores_host_header(client):
    # Internal health checks use an address that is not in ALLOWED_HOSTS.
    assert client.get(reverse("healthz"), HTTP_HOST="10.0.0.7:8000").status_code == 200


def test_healthz_rejects_post(client):
    assert client.post(reverse("healthz")).status_code == 405


class TestJobs:
    url = reverse("run-job", args=["purge-deleted"])

    def test_requires_token(self, client):
        assert client.post(self.url).status_code == 403
        assert client.post(self.url, HTTP_AUTHORIZATION="Bearer wrong").status_code == 403

    def test_disabled_when_token_unset(self, client, settings):
        settings.JOB_TOKEN = ""
        assert client.post(self.url, HTTP_AUTHORIZATION="Bearer ").status_code == 403

    def test_unknown_job(self, client):
        url = reverse("run-job", args=["nope"])
        assert client.post(url, HTTP_AUTHORIZATION="Bearer test-job-token").status_code == 404

    def test_runs_purge(self, client):
        User = get_user_model()
        u = User.objects.create_user(username="gone", email="gone@example.com", password="x")
        u.request_deletion()
        User.objects.filter(pk=u.pk).update(deletion_requested_at=timezone.now() - timedelta(days=40))
        res = client.post(self.url, HTTP_AUTHORIZATION="Bearer test-job-token")
        assert res.status_code == 200
        assert res.json()["output"] == "Purged 1 account(s)."
        assert not User.objects.filter(pk=u.pk).exists()
