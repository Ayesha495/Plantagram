from datetime import datetime, timedelta
from unittest import mock

import pytest
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.management import call_command
from django.urls import reverse
from django.utils import timezone

from users import services
from users.models import PushToken

pytestmark = pytest.mark.django_db
User = get_user_model()


# --- Signup (US-ACC-1) ------------------------------------------------------
class TestSignup:
    url = reverse("auth-signup")

    def payload(self, **overrides):
        data = {
            "name": "Bilal Amjad",
            "username": "bilal_grows",
            "email": "Bilal@Example.com",
            "password": "Sunny-Balcony-42",
        }
        data.update(overrides)
        return data

    def test_creates_user_and_returns_tokens(self, api_client):
        res = api_client.post(self.url, self.payload(), format="json")
        assert res.status_code == 201
        assert set(res.data["tokens"]) == {"access", "refresh"}
        assert res.data["user"]["username"] == "bilal_grows"
        assert res.data["user"]["email"] == "bilal@example.com"
        assert res.data["is_new"] is True
        assert "password" not in res.data["user"]

    def test_username_unique_case_insensitive(self, api_client, user):
        res = api_client.post(self.url, self.payload(username="AMNA"), format="json")
        assert res.status_code == 400
        assert "username" in res.data

    def test_email_unique_case_insensitive(self, api_client, user):
        res = api_client.post(self.url, self.payload(email="AMNA@example.com"), format="json")
        assert res.status_code == 400
        assert "email" in res.data

    def test_weak_password_rejected(self, api_client):
        res = api_client.post(self.url, self.payload(password="12345678"), format="json")
        assert res.status_code == 400
        assert "password" in res.data["non_field_errors"][0].lower() or res.data

    def test_invalid_username_rejected(self, api_client):
        res = api_client.post(self.url, self.payload(username="no spaces!"), format="json")
        assert res.status_code == 400
        assert "username" in res.data


# --- Login (US-ACC-2) -------------------------------------------------------
class TestLogin:
    url = reverse("auth-login")

    @pytest.mark.parametrize("identifier", ["amna", "AMNA", "amna@example.com", "Amna@Example.com"])
    def test_login_with_username_or_email(self, api_client, user, password, identifier):
        res = api_client.post(self.url, {"identifier": identifier, "password": password}, format="json")
        assert res.status_code == 200
        assert res.data["user"]["id"] == user.id
        assert "access" in res.data["tokens"]

    def test_legacy_email_field_still_works(self, api_client, user, password):
        res = api_client.post(self.url, {"email": "amna@example.com", "password": password}, format="json")
        assert res.status_code == 200

    def test_wrong_password_and_unknown_user_give_same_error(self, api_client, user):
        bad_pw = api_client.post(self.url, {"identifier": "amna", "password": "nope"}, format="json")
        unknown = api_client.post(self.url, {"identifier": "ghost", "password": "nope"}, format="json")
        assert bad_pw.status_code == unknown.status_code == 401
        assert bad_pw.data == unknown.data

    def test_missing_identifier(self, api_client):
        res = api_client.post(self.url, {"password": "x"}, format="json")
        assert res.status_code == 400

    def test_five_failures_per_minute_are_throttled(self, api_client, user, password):
        for _ in range(5):
            api_client.post(self.url, {"identifier": "amna", "password": "wrong"}, format="json")
        res = api_client.post(self.url, {"identifier": "amna", "password": password}, format="json")
        assert res.status_code == 429

    def test_success_resets_failure_count(self, api_client, user, password):
        for _ in range(4):
            api_client.post(self.url, {"identifier": "amna", "password": "wrong"}, format="json")
        assert api_client.post(self.url, {"identifier": "amna", "password": password}).status_code == 200
        for _ in range(4):
            api_client.post(self.url, {"identifier": "amna", "password": "wrong"}, format="json")
        assert api_client.post(self.url, {"identifier": "amna", "password": password}).status_code == 200

    def test_inactive_user_cannot_log_in(self, api_client, user, password):
        user.is_active = False
        user.save()
        res = api_client.post(self.url, {"identifier": "amna", "password": password}, format="json")
        assert res.status_code == 401


# --- Refresh / logout -------------------------------------------------------
class TestTokens:
    def test_refresh_rotates_and_blacklists(self, api_client, user):
        tokens = services.issue_tokens(user)
        res = api_client.post(reverse("auth-refresh"), {"refresh": tokens["refresh"]}, format="json")
        assert res.status_code == 200
        assert "access" in res.data and "refresh" in res.data
        reused = api_client.post(reverse("auth-refresh"), {"refresh": tokens["refresh"]}, format="json")
        assert reused.status_code == 401

    def test_logout_blacklists_refresh(self, api_client, user):
        tokens = services.issue_tokens(user)
        assert api_client.post(reverse("auth-logout"), {"refresh": tokens["refresh"]}).status_code == 204
        res = api_client.post(reverse("auth-refresh"), {"refresh": tokens["refresh"]}, format="json")
        assert res.status_code == 401

    def test_logout_with_garbage_token_is_harmless(self, api_client):
        assert api_client.post(reverse("auth-logout"), {"refresh": "garbage"}).status_code == 204

    def test_access_token_authenticates(self, api_client, user):
        tokens = services.issue_tokens(user)
        api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {tokens['access']}")
        assert api_client.get(reverse("me")).status_code == 200


# --- Google (US-ACC-3) ------------------------------------------------------
GOOGLE_CLAIMS = {
    "aud": "test-client-id.apps.googleusercontent.com",
    "email": "sarah.zia@gmail.com",
    "email_verified": True,
    "name": "Sarah Zia",
    "picture": "https://lh3.googleusercontent.com/a/photo",
}


class TestGoogle:
    url = reverse("auth-google")

    @mock.patch("google.oauth2.id_token.verify_oauth2_token", return_value=GOOGLE_CLAIMS)
    def test_new_google_user_is_created(self, _verify, api_client):
        res = api_client.post(self.url, {"id_token": "tok"}, format="json")
        assert res.status_code == 201
        assert res.data["is_new"] is True
        created = User.objects.get(email="sarah.zia@gmail.com")
        assert created.username == "sarah.zia"
        assert created.name == "Sarah Zia"
        assert not created.has_usable_password()

    @mock.patch("google.oauth2.id_token.verify_oauth2_token")
    def test_existing_email_is_linked(self, verify, api_client, user):
        verify.return_value = {**GOOGLE_CLAIMS, "email": "AMNA@example.com"}
        res = api_client.post(self.url, {"id_token": "tok"}, format="json")
        assert res.status_code == 200
        assert res.data["is_new"] is False
        assert res.data["user"]["id"] == user.id
        assert User.objects.count() == 1

    @mock.patch("google.oauth2.id_token.verify_oauth2_token")
    def test_username_collision_gets_suffix(self, verify, api_client, django_user_model):
        django_user_model.objects.create_user(username="sarah.zia", email="other@example.com", password="x")
        verify.return_value = GOOGLE_CLAIMS
        res = api_client.post(self.url, {"id_token": "tok"}, format="json")
        assert res.data["user"]["username"] == "sarah.zia2"

    @mock.patch("google.oauth2.id_token.verify_oauth2_token", side_effect=ValueError("bad"))
    def test_invalid_token(self, _verify, api_client):
        res = api_client.post(self.url, {"id_token": "tok"}, format="json")
        assert res.status_code == 401
        assert res.data["code"] == "invalid_google_token"

    @mock.patch("google.oauth2.id_token.verify_oauth2_token")
    def test_wrong_audience(self, verify, api_client):
        verify.return_value = {**GOOGLE_CLAIMS, "aud": "someone-else"}
        assert api_client.post(self.url, {"id_token": "tok"}, format="json").status_code == 401

    @mock.patch("google.oauth2.id_token.verify_oauth2_token")
    def test_unverified_email(self, verify, api_client):
        verify.return_value = {**GOOGLE_CLAIMS, "email_verified": False}
        assert api_client.post(self.url, {"id_token": "tok"}, format="json").status_code == 401

    def test_not_configured(self, api_client, settings):
        settings.GOOGLE_OAUTH_CLIENT_IDS = []
        assert api_client.post(self.url, {"id_token": "tok"}, format="json").status_code == 401

    @mock.patch("google.oauth2.id_token.verify_oauth2_token")
    def test_pending_deletion_offers_restore(self, verify, api_client, user):
        user.request_deletion()
        verify.return_value = {**GOOGLE_CLAIMS, "email": user.email}
        res = api_client.post(self.url, {"id_token": "tok"}, format="json")
        assert res.status_code == 403
        assert res.data["code"] == "account_pending_deletion"


# --- Password reset (US-ACC-4) ----------------------------------------------
class TestPasswordReset:
    url = reverse("auth-password-reset")
    confirm_url = reverse("auth-password-reset-confirm")

    def test_same_response_for_known_and_unknown_email(self, api_client, user):
        known = api_client.post(self.url, {"email": "AMNA@example.com"}, format="json")
        unknown = api_client.post(self.url, {"email": "ghost@example.com"}, format="json")
        assert known.status_code == unknown.status_code == 200
        assert known.data == unknown.data
        assert len(mail.outbox) == 1
        assert mail.outbox[0].to == ["amna@example.com"]

    def _link_parts(self):
        body = mail.outbox[-1].body
        query = body.split("reset-password?")[1].split()[0]
        parts = dict(p.split("=", 1) for p in query.split("&"))
        return parts["uid"], parts["token"]

    def test_confirm_sets_new_password_once(self, api_client, user):
        api_client.post(self.url, {"email": user.email}, format="json")
        uid, token = self._link_parts()
        payload = {"uid": uid, "token": token, "new_password": "Fresh-Leaves-77"}
        assert api_client.post(self.confirm_url, payload, format="json").status_code == 200
        user.refresh_from_db()
        assert user.check_password("Fresh-Leaves-77")
        # Single use: the token is tied to the old password hash.
        payload["new_password"] = "Another-Pass-88"
        assert api_client.post(self.confirm_url, payload, format="json").status_code == 400

    def test_confirm_revokes_existing_refresh_tokens(self, api_client, user):
        old = services.issue_tokens(user)
        api_client.post(self.url, {"email": user.email}, format="json")
        uid, token = self._link_parts()
        api_client.post(
            self.confirm_url, {"uid": uid, "token": token, "new_password": "Fresh-Leaves-77"}, format="json"
        )
        res = api_client.post(reverse("auth-refresh"), {"refresh": old["refresh"]}, format="json")
        assert res.status_code == 401

    def test_expired_token_rejected(self, api_client, user, settings):
        api_client.post(self.url, {"email": user.email}, format="json")
        uid, token = self._link_parts()
        later = datetime.now() + timedelta(hours=1, minutes=1)  # the generator uses naive time
        with mock.patch("django.contrib.auth.tokens.PasswordResetTokenGenerator._now", return_value=later):
            res = api_client.post(
                self.confirm_url,
                {"uid": uid, "token": token, "new_password": "Fresh-Leaves-77"},
                format="json",
            )
        assert res.status_code == 400

    def test_bad_uid_and_weak_password(self, api_client, user):
        bad = api_client.post(
            self.confirm_url, {"uid": "zzz", "token": "x", "new_password": "Fresh-Leaves-77"}, format="json"
        )
        assert bad.status_code == 400
        api_client.post(self.url, {"email": user.email}, format="json")
        uid, token = self._link_parts()
        weak = api_client.post(
            self.confirm_url, {"uid": uid, "token": token, "new_password": "123"}, format="json"
        )
        assert weak.status_code == 400
        assert "new_password" in weak.data


# --- Profile (/api/me/) -----------------------------------------------------
class TestMe:
    def test_requires_auth(self, api_client):
        assert api_client.get(reverse("me")).status_code == 401

    def test_get_profile(self, auth_client, user):
        res = auth_client.get(reverse("me"))
        assert res.status_code == 200
        assert res.data["username"] == "amna"

    def test_patch_profile(self, auth_client, user):
        res = auth_client.patch(
            reverse("me"),
            {"bio": "Balcony herbs", "location": "Lahore", "language_preference": "ur", "is_private": True},
            format="json",
        )
        assert res.status_code == 200
        user.refresh_from_db()
        assert (user.bio, user.location, user.language_preference, user.is_private) == (
            "Balcony herbs",
            "Lahore",
            "ur",
            True,
        )

    def test_cannot_patch_read_only_fields(self, auth_client, user):
        auth_client.patch(reverse("me"), {"total_petal_points": 9999, "username": "hacker"}, format="json")
        user.refresh_from_db()
        assert user.total_petal_points == 0
        assert user.username == "amna"

    def test_invalid_language(self, auth_client):
        assert (
            auth_client.patch(reverse("me"), {"language_preference": "fr"}, format="json").status_code == 400
        )


# --- Deletion with grace (Account Deletion and Export) ----------------------
class TestDeletion:
    def test_delete_deactivates_and_revokes_tokens(self, api_client, user, password):
        tokens = services.issue_tokens(user)
        api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {tokens['access']}")
        res = api_client.delete(reverse("me"))
        assert res.status_code == 200
        assert res.data["purge_at"]
        user.refresh_from_db()
        assert not user.is_active and user.deletion_requested_at
        # Access token no longer works for an inactive user; refresh is blacklisted.
        assert api_client.get(reverse("me")).status_code == 401
        api_client.credentials()
        assert api_client.post(reverse("auth-refresh"), {"refresh": tokens["refresh"]}).status_code == 401

    def test_login_during_grace_offers_restore(self, api_client, user, password):
        user.request_deletion()
        res = api_client.post(
            reverse("auth-login"), {"identifier": "amna", "password": password}, format="json"
        )
        assert res.status_code == 403
        assert res.data["code"] == "account_pending_deletion"
        restore = api_client.post(
            reverse("auth-restore"), {"restore_token": res.data["restore_token"]}, format="json"
        )
        assert restore.status_code == 200
        assert "access" in restore.data["tokens"]
        user.refresh_from_db()
        assert user.is_active and user.deletion_requested_at is None

    def test_wrong_password_during_grace_gets_generic_error(self, api_client, user):
        user.request_deletion()
        res = api_client.post(reverse("auth-login"), {"identifier": "amna", "password": "x"}, format="json")
        assert res.status_code == 401
        assert "restore_token" not in res.data

    def test_bad_restore_token(self, api_client):
        res = api_client.post(reverse("auth-restore"), {"restore_token": "forged"}, format="json")
        assert res.status_code == 400

    def test_restore_token_for_active_user_rejected(self, api_client, user):
        token = services.make_restore_token(user)
        assert api_client.post(reverse("auth-restore"), {"restore_token": token}).status_code == 400

    def test_purge_command_removes_only_expired(self, django_user_model, user):
        fresh = django_user_model.objects.create_user(username="fresh", email="f@example.com", password="x")
        fresh.request_deletion()
        user.request_deletion()
        django_user_model.objects.filter(pk=user.pk).update(
            deletion_requested_at=timezone.now() - timedelta(days=31)
        )
        call_command("purge_deleted_users", "--dry-run")
        assert django_user_model.objects.filter(pk=user.pk).exists()
        call_command("purge_deleted_users")
        assert not django_user_model.objects.filter(pk=user.pk).exists()
        assert django_user_model.objects.filter(pk=fresh.pk).exists()
        # Idempotent.
        call_command("purge_deleted_users")

    def test_expired_grace_cannot_restore(self, api_client, user, password):
        user.request_deletion()
        User.objects.filter(pk=user.pk).update(deletion_requested_at=timezone.now() - timedelta(days=31))
        res = api_client.post(
            reverse("auth-login"), {"identifier": "amna", "password": password}, format="json"
        )
        assert res.status_code == 401


# --- Push tokens ------------------------------------------------------------
class TestPushTokens:
    url = reverse("push-tokens")

    def test_register_is_idempotent_and_moves_between_users(self, auth_client, user, django_user_model):
        token = "ExponentPushToken[abc123]"
        assert auth_client.post(self.url, {"token": token}, format="json").status_code == 204
        assert auth_client.post(self.url, {"token": token}, format="json").status_code == 204
        assert PushToken.objects.filter(token=token, user=user).count() == 1
        other = django_user_model.objects.create_user(username="umer", email="u@example.com", password="x")
        auth_client.force_authenticate(other)
        auth_client.post(self.url, {"token": token}, format="json")
        assert PushToken.objects.get(token=token).user == other

    def test_delete(self, auth_client, user):
        PushToken.objects.create(user=user, token="ExponentPushToken[x]")
        assert (
            auth_client.delete(self.url, {"token": "ExponentPushToken[x]"}, format="json").status_code == 204
        )
        assert not PushToken.objects.exists()

    def test_requires_auth(self, api_client):
        assert api_client.post(self.url, {"token": "t"}).status_code == 401


# --- Backend + admin --------------------------------------------------------
class TestBackendAndAdmin:
    def test_backend_accepts_email(self, user, password):
        from django.contrib.auth import authenticate

        assert authenticate(username="AMNA@example.com", password=password) == user
        assert authenticate(username="nobody", password=password) is None
        assert authenticate(username="amna", password=None) is None

    def test_admin_requires_staff(self, client, user):
        assert client.get("/admin/").status_code == 302

    def test_admin_pages_render_for_staff(self, client, admin_user, user):
        client.force_login(admin_user)
        assert client.get("/admin/").status_code == 200
        assert client.get(reverse("admin:users_user_changelist")).status_code == 200
        assert client.get(reverse("admin:users_user_change", args=[user.pk])).status_code == 200
        assert client.get(reverse("admin:plants_plant_changelist")).status_code == 200
        assert client.get(reverse("admin:plants_plant_add")).status_code == 200

    def test_admin_restore_action(self, client, admin_user, user):
        user.request_deletion()
        client.force_login(admin_user)
        client.post(
            reverse("admin:users_user_changelist"),
            {"action": "restore_accounts", "_selected_action": [user.pk]},
        )
        user.refresh_from_db()
        assert user.is_active
