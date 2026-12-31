
from rest_framework import serializers
from django.contrib.auth.models import User


class UserRegistrationSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        help_text="Enter a unique username."
    )

    password = serializers.CharField(
        write_only=True,
        help_text="Enter a password. It will not be included in API responses."
    )

    email = serializers.EmailField(
        required=True,
        help_text="Enter a valid email address."
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user
class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'is_staff', 'is_superuser']