"""Auth helpers shared by the views: tokens, login throttling, Google, reset email."""

import re

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.core import signing
from django.core.cache import cache
from django.core.mail import send_mail
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from rest_framework_simplejwt.tokens import RefreshToken

RESTORE_SALT = "users.restore"
RESTORE_MAX_AGE_SECONDS = 15 * 60


def issue_tokens(user):
    refresh = RefreshToken.for_user(user)
    return {"refresh": str(refresh), "access": str(refresh.access_token)}


# --- Login failure throttle (5 failures / minute per identifier) ------------
# Keyed on the identifier only: X-Forwarded-For can be spoofed, so an IP key
# would let an attacker rotate around the limit.
def _failure_key(identifier):
    return f"login-fail:{(identifier or '').strip().lower()}"


def login_is_locked(identifier):
    return cache.get(_failure_key(identifier), 0) >= settings.LOGIN_FAILURE_LIMIT


def record_login_failure(identifier):
    key = _failure_key(identifier)
    if cache.add(key, 1, settings.LOGIN_FAILURE_WINDOW_SECONDS):
        return
    try:
        cache.incr(key)
    except ValueError:
        cache.set(key, 1, settings.LOGIN_FAILURE_WINDOW_SECONDS)


def clear_login_failures(identifier):
    cache.delete(_failure_key(identifier))


# --- Grace-period restore token ---------------------------------------------
def make_restore_token(user):
    return signing.dumps({"uid": user.pk}, salt=RESTORE_SALT)


def read_restore_token(token):
    """Return the user id in a valid restore token, or None."""
    try:
        data = signing.loads(token, salt=RESTORE_SALT, max_age=RESTORE_MAX_AGE_SECONDS)
    except signing.BadSignature:
        return None
    return data.get("uid")


# --- Google sign-in ---------------------------------------------------------
class GoogleTokenError(Exception):
    pass


def verify_google_id_token(token):
    """Verify a Google ID token's signature, audience and email; return its claims."""
    from google.auth.transport import requests as google_requests
    from google.oauth2 import id_token

    audiences = settings.GOOGLE_OAUTH_CLIENT_IDS
    if not audiences:
        raise GoogleTokenError("Google sign-in is not configured.")
    try:
        claims = id_token.verify_oauth2_token(token, google_requests.Request(), audience=None)
    except ValueError as exc:
        raise GoogleTokenError("Invalid Google token.") from exc
    if claims.get("aud") not in audiences:
        raise GoogleTokenError("Invalid Google token audience.")
    if not claims.get("email") or not claims.get("email_verified"):
        raise GoogleTokenError("Google account email is not verified.")
    return claims


def unique_username_from(email):
    User = get_user_model()
    base = re.sub(r"[^A-Za-z0-9_.]", "", email.split("@")[0])[:24]
    if len(base) < 3:
        base = f"{base}_gardener"[:24]
    candidate, n = base, 1
    while User.objects.filter(username__iexact=candidate).exists():
        n += 1
        candidate = f"{base}{n}"
    return candidate


# --- Password reset ---------------------------------------------------------
def send_password_reset_email(user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    link = settings.PASSWORD_RESET_URL.format(uid=uid, token=token)
    send_mail(
        subject="Reset your Plantagram password",
        message=(
            f"Hi {user.name or user.username},\n\n"
            "Someone asked to reset the password for your Plantagram account.\n"
            f"Open this link within 1 hour to choose a new one:\n\n{link}\n\n"
            "If this wasn't you, ignore this email and your password stays the same.\n"
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )
