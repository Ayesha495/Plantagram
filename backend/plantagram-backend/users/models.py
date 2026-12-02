from datetime import timedelta

from django.conf import settings
from django.contrib.auth.models import AbstractUser, UserManager
from django.core.validators import RegexValidator
from django.db import models
from django.db.models.functions import Lower
from django.utils import timezone

username_validator = RegexValidator(
    regex=r"^[A-Za-z0-9_.]{3,30}$",
    message="Use 3-30 letters, numbers, dots or underscores.",
)


class PlantagramUserManager(UserManager):
    def get_by_identifier(self, identifier):
        """Case-insensitive lookup by username or email. Raises DoesNotExist."""
        identifier = (identifier or "").strip()
        field = "email__iexact" if "@" in identifier else "username__iexact"
        return self.get(**{field: identifier})


class User(AbstractUser):
    class Language(models.TextChoices):
        ENGLISH = "en", "English"
        URDU = "ur", "Urdu"

    # Display name shown on the profile ("name" on the signup screen).
    name = models.CharField(max_length=150, blank=True)
    email = models.EmailField(unique=True)
    bio = models.CharField(max_length=300, blank=True)
    profile_picture = models.URLField(blank=True, null=True)
    # City-level only (ADR-039).
    location = models.CharField(max_length=255, blank=True, null=True)
    language_preference = models.CharField(max_length=10, choices=Language.choices, default=Language.ENGLISH)
    is_private = models.BooleanField(default=False)
    # Set when the user deletes their account; purged after the grace period (ADR-096).
    deletion_requested_at = models.DateTimeField(blank=True, null=True)

    # Gamification fields (reworked in S06).
    streak_count = models.IntegerField(default=0)
    total_petal_points = models.IntegerField(default=0)
    league = models.CharField(
        max_length=20,
        default="Bronze",
        choices=[
            ("Bronze", "Bronze"),
            ("Silver", "Silver"),
            ("Gold", "Gold"),
            ("Platinum", "Platinum"),
            ("Emerald", "Emerald"),
            ("Ruby", "Ruby"),
            ("Diamond", "Diamond"),
        ],
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = PlantagramUserManager()

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["email"]

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
        constraints = [
            models.UniqueConstraint(Lower("username"), name="user_username_ci_unique"),
            models.UniqueConstraint(Lower("email"), name="user_email_ci_unique"),
        ]

    def __str__(self):
        return f"@{self.username}"

    def save(self, *args, **kwargs):
        if self.email:
            self.email = self.email.strip().lower()
        super().save(*args, **kwargs)

    # --- Deletion with grace period ------------------------------------------
    @property
    def purge_at(self):
        if not self.deletion_requested_at:
            return None
        return self.deletion_requested_at + timedelta(days=settings.ACCOUNT_DELETION_GRACE_DAYS)

    @property
    def is_pending_deletion(self):
        return self.deletion_requested_at is not None and timezone.now() < self.purge_at

    def request_deletion(self):
        self.deletion_requested_at = timezone.now()
        self.is_active = False
        self.save(update_fields=["deletion_requested_at", "is_active", "updated_at"])

    def restore(self):
        self.deletion_requested_at = None
        self.is_active = True
        self.save(update_fields=["deletion_requested_at", "is_active", "updated_at"])


class PushToken(models.Model):
    """An Expo push token for one of the user's devices."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="push_tokens")
    token = models.CharField(max_length=255, unique=True)
    platform = models.CharField(max_length=10, default="android")
    created_at = models.DateTimeField(auto_now_add=True)
    last_seen_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user} · {self.token[:24]}"
