from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group
from unfold.admin import ModelAdmin, TabularInline
from unfold.decorators import action
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm

from .models import PushToken, User

# Re-register Group with the Unfold theme.
admin.site.unregister(Group)


@admin.register(Group)
class GroupAdmin(ModelAdmin):
    search_fields = ["name"]


class PushTokenInline(TabularInline):
    model = PushToken
    extra = 0
    readonly_fields = ["token", "platform", "created_at", "last_seen_at"]
    can_delete = True


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm

    list_display = [
        "username",
        "email",
        "name",
        "location",
        "total_petal_points",
        "league",
        "is_staff",
        "is_active",
        "deletion_requested_at",
        "created_at",
    ]
    list_filter = ["is_staff", "is_active", "is_private", "league", "language_preference"]
    search_fields = ["username", "email", "name"]
    ordering = ["-created_at"]
    readonly_fields = ["created_at", "updated_at", "last_login", "date_joined"]
    inlines = [PushTokenInline]
    actions = ["restore_accounts"]

    fieldsets = (
        (None, {"fields": ("username", "email", "password")}),
        (
            "Profile",
            {"fields": ("name", "bio", "profile_picture", "location", "language_preference", "is_private")},
        ),
        ("Gamification", {"fields": ("streak_count", "total_petal_points", "league")}),
        (
            "Access",
            {"fields": ("is_active", "is_staff", "is_superuser", "groups", "deletion_requested_at")},
        ),
        ("Dates", {"fields": ("last_login", "date_joined", "created_at", "updated_at")}),
    )
    add_fieldsets = (
        (None, {"classes": ("wide",), "fields": ("username", "email", "password1", "password2")}),
    )

    @action(description="Restore selected accounts (cancel pending deletion)")
    def restore_accounts(self, request, queryset):
        restored = 0
        for user in queryset.filter(deletion_requested_at__isnull=False):
            user.restore()
            restored += 1
        self.message_user(request, f"Restored {restored} account(s).")
