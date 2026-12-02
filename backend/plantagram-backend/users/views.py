from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.tokens import default_token_generator
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from django.utils.encoding import force_str
from django.utils.http import urlsafe_base64_decode
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken
from rest_framework_simplejwt.tokens import RefreshToken

from . import services
from .models import PushToken
from .serializers import (
    GoogleAuthSerializer,
    LoginSerializer,
    PasswordResetConfirmSerializer,
    PasswordResetSerializer,
    PushTokenSerializer,
    RestoreSerializer,
    SignupSerializer,
    UserSerializer,
)

User = get_user_model()

INVALID_CREDENTIALS = {"code": "invalid_credentials", "detail": "Invalid username/email or password."}


def auth_response(user, http_status=status.HTTP_200_OK, **extra):
    return Response(
        {"user": UserSerializer(user).data, "tokens": services.issue_tokens(user), **extra},
        status=http_status,
    )


def pending_deletion_response(user):
    """Login during the grace period: offer a restore instead of signing in (ADR-096)."""
    return Response(
        {
            "code": "account_pending_deletion",
            "detail": "This account is scheduled for deletion. Restore it to continue.",
            "purge_at": user.purge_at,
            "restore_token": services.make_restore_token(user),
        },
        status=status.HTTP_403_FORBIDDEN,
    )


def blacklist_all_tokens(user):
    for token in OutstandingToken.objects.filter(user=user):
        BlacklistedToken.objects.get_or_create(token=token)


class SignupView(APIView):
    """POST /api/auth/signup/ — create an account and sign in (US-ACC-1)."""

    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "signup"

    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return auth_response(user, status.HTTP_201_CREATED, is_new=True)


class LoginView(APIView):
    """POST /api/auth/login/ — username or email + password (US-ACC-2)."""

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        identifier = serializer.validated_data["identifier"]
        password = serializer.validated_data["password"]

        if services.login_is_locked(identifier):
            return Response(
                {"code": "too_many_attempts", "detail": "Too many attempts. Try again in a minute."},
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )

        try:
            user = User.objects.get_by_identifier(identifier)
        except User.DoesNotExist:
            User().set_password(password)  # keep timing similar to a real check
            user = None

        if user is None or not user.check_password(password):
            services.record_login_failure(identifier)
            return Response(INVALID_CREDENTIALS, status=status.HTTP_401_UNAUTHORIZED)

        services.clear_login_failures(identifier)
        if user.is_pending_deletion:
            return pending_deletion_response(user)
        if not user.is_active:
            return Response(INVALID_CREDENTIALS, status=status.HTTP_401_UNAUTHORIZED)
        return auth_response(user, is_new=False)


class GoogleAuthView(APIView):
    """POST /api/auth/google/ — sign in or sign up with a Google ID token (US-ACC-3)."""

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = GoogleAuthSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            claims = services.verify_google_id_token(serializer.validated_data["id_token"])
        except services.GoogleTokenError as exc:
            return Response(
                {"code": "invalid_google_token", "detail": str(exc)},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        email = claims["email"].strip().lower()
        user = User.objects.filter(email__iexact=email).first()
        if user is not None:
            if user.is_pending_deletion:
                return pending_deletion_response(user)
            if not user.is_active:
                return Response(INVALID_CREDENTIALS, status=status.HTTP_401_UNAUTHORIZED)
            return auth_response(user, is_new=False)

        with transaction.atomic():
            user = User(
                username=services.unique_username_from(email),
                email=email,
                name=claims.get("name", "")[:150],
                profile_picture=claims.get("picture") or None,
            )
            user.set_unusable_password()
            user.save()
        return auth_response(user, status.HTTP_201_CREATED, is_new=True)


class LogoutView(APIView):
    """POST /api/auth/logout/ — blacklist the given refresh token."""

    permission_classes = [AllowAny]

    def post(self, request):
        try:
            RefreshToken(request.data.get("refresh", "")).blacklist()
        except TokenError:
            pass
        return Response(status=status.HTTP_204_NO_CONTENT)


class RestoreView(APIView):
    """POST /api/auth/restore/ — undo a pending deletion with the token from login."""

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RestoreSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        uid = services.read_restore_token(serializer.validated_data["restore_token"])
        user = User.objects.filter(pk=uid).first() if uid else None
        if user is None or not user.is_pending_deletion:
            return Response(
                {"code": "invalid_restore_token", "detail": "This restore link is invalid or expired."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user.restore()
        return auth_response(user)


class PasswordResetView(APIView):
    """POST /api/auth/password/reset/ — same answer whether or not the email exists (US-ACC-4)."""

    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "password_reset"

    def post(self, request):
        serializer = PasswordResetSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = User.objects.filter(email__iexact=serializer.validated_data["email"], is_active=True).first()
        if user is not None:
            services.send_password_reset_email(user)
        return Response(
            {"detail": "If an account uses that email, a reset link is on its way."},
            status=status.HTTP_200_OK,
        )


class PasswordResetConfirmView(APIView):
    """POST /api/auth/password/reset/confirm/ — single-use token, valid 1 hour."""

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        try:
            uid = force_str(urlsafe_base64_decode(data["uid"]))
            user = User.objects.get(pk=uid, is_active=True)
        except (ValueError, TypeError, OverflowError, User.DoesNotExist):
            user = None
        if user is None or not default_token_generator.check_token(user, data["token"]):
            return Response(
                {"code": "invalid_reset_token", "detail": "This reset link is invalid or expired."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            validate_password(data["new_password"], user=user)
        except DjangoValidationError as exc:
            return Response({"new_password": exc.messages}, status=status.HTTP_400_BAD_REQUEST)
        user.set_password(data["new_password"])
        user.save(update_fields=["password", "updated_at"])
        blacklist_all_tokens(user)
        return Response({"detail": "Password updated. Log in with your new password."})


class MeView(APIView):
    """GET/PATCH/DELETE /api/me/ — own profile; DELETE starts the 30-day grace period."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)

    def patch(self, request):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request):
        user = request.user
        user.request_deletion()
        blacklist_all_tokens(user)
        return Response(
            {"detail": "Your account is deactivated and will be erased.", "purge_at": user.purge_at},
            status=status.HTTP_200_OK,
        )


class PushTokenView(APIView):
    """POST /api/push-tokens/ registers a device; DELETE removes it (on logout)."""

    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PushTokenSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        PushToken.objects.update_or_create(
            token=serializer.validated_data["token"],
            defaults={
                "user": request.user,
                "platform": serializer.validated_data.get("platform", "android"),
            },
        )
        return Response(status=status.HTTP_204_NO_CONTENT)

    def delete(self, request):
        PushToken.objects.filter(user=request.user, token=request.data.get("token", "")).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
