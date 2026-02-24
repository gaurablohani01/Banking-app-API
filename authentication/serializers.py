from django.contrib.auth.models import User
from rest_framework import serializers
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email', 'password', 'password2')

    def validate(self, data):
        if data["password"] != data["password2"]:
            raise serializers.ValidationError({"password": "Passwords must match."})

        if User.objects.filter(email=data["email"].lower()).exists():
            raise serializers.ValidationError({"email": "A user with this email already exists."})

        if User.objects.filter(username=data["username"].lower()).exists():
            raise serializers.ValidationError({"username": "A user with this username already exists."})

        return data

    def create(self, validated_data):
        validated_data.pop("password2")

        user = User.objects.create(
            first_name=validated_data["first_name"].capitalize(),
            last_name=validated_data["last_name"].capitalize(),
            email=validated_data["email"].lower(),
            username=validated_data["username"].lower(),
        )

        user.set_password(validated_data["password"])
        user.save()

        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})

    def validate(self, data):
        user = authenticate(
            username=data.get("username"),
            password=data.get("password")
        )

        if not user:
            raise serializers.ValidationError("Invalid username or password.")

        data["user"] = user
        return data


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email')