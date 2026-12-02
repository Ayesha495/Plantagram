from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from .models import PushToken, username_validator

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """The signed-in user's own profile (GET/PATCH /api/me/)."""

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "name",
            "email",
            "bio",
            "profile_picture",
            "location",
            "language_preference",
            "is_private",
            "streak_count",
            "total_petal_points",
            "league",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "username",
            "email",
            "streak_count",
            "total_petal_points",
            "league",
            "created_at",
        ]


class SignupSerializer(serializers.ModelSerializer):
    username = serializers.CharField(max_length=30, validators=[username_validator])
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, style={"input_type": "password"})

    class Meta:
        model = User
        fields = ["name", "username", "email", "password", "location", "language_preference"]
        extra_kwargs = {"name": {"required": False}}

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("This username is taken.")
        return value

    def validate_email(self, value):
        value = value.strip().lower()
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("An account with this email already exists.")
        return value

    def validate(self, attrs):
        candidate = User(username=attrs["username"], email=attrs["email"], name=attrs.get("name", ""))
        validate_password(attrs["password"], user=candidate)
        return attrs

    def create(self, validated_data):
        password = validated_data.pop("password")
        return User.objects.create_user(password=password, **validated_data)


class LoginSerializer(serializers.Serializer):
    # One field takes a username or an email. "email"/"username" are accepted as aliases.
    identifier = serializers.CharField(required=False)
    email = serializers.CharField(required=False, write_only=True)
    username = serializers.CharField(required=False, write_only=True)
    password = serializers.CharField(write_only=True, style={"input_type": "password"})

    def validate(self, attrs):
        identifier = attrs.get("identifier") or attrs.get("email") or attrs.get("username")
        if not identifier:
            raise serializers.ValidationError({"identifier": "Enter your username or email."})
        attrs["identifier"] = identifier.strip()
        return attrs


class GoogleAuthSerializer(serializers.Serializer):
    id_token = serializers.CharField()


class RestoreSerializer(serializers.Serializer):
    restore_token = serializers.CharField()


class PasswordResetSerializer(serializers.Serializer):
    email = serializers.EmailField()


class PasswordResetConfirmSerializer(serializers.Serializer):
    uid = serializers.CharField()
    token = serializers.CharField()
    new_password = serializers.CharField(write_only=True, style={"input_type": "password"})


class PushTokenSerializer(serializers.ModelSerializer):
    class Meta:
        model = PushToken
        fields = ["token", "platform"]
        extra_kwargs = {"token": {"validators": []}}
