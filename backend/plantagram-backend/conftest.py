import os

# Tests never read the developer's .env secrets for anything that matters.
os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("DEBUG", "False")
os.environ.setdefault("SECURE_SSL_REDIRECT", "False")

import pytest  # noqa: E402
from django.core.cache import cache  # noqa: E402
from rest_framework.test import APIClient  # noqa: E402


@pytest.fixture(autouse=True)
def _test_settings(settings):
    settings.EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
    settings.GOOGLE_OAUTH_CLIENT_IDS = ["test-client-id.apps.googleusercontent.com"]
    settings.JOB_TOKEN = "test-job-token"
    settings.PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
    settings.STORAGES = {
        **settings.STORAGES,
        "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
    }
    cache.clear()
    yield
    cache.clear()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def password():
    return "Gr33n-Thumb-2026!"


@pytest.fixture
def user(django_user_model, password):
    return django_user_model.objects.create_user(
        username="amna", email="amna@example.com", password=password, name="Amna"
    )


@pytest.fixture
def auth_client(api_client, user):
    api_client.force_authenticate(user)
    return api_client
