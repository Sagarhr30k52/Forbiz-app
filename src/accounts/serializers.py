from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True, required=True, validators=[validate_password]
    )
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = (
            "email",
            "first_name",
            "last_name",
            "mobile_number",
            "password",
            "password2",
        )

    # def get_username(self, validated_data):
    #     return validated_data["first_name"] + validated_data["last_name"]

    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError(
                {"password": "Password fields didn't match."}
            )
        return attrs

    def create(self, validated_data):
        validated_data.pop("password2")
        # username = self.get_username(validated_data)
        user = User.objects.create_user(
            # username=username,2
            email=validated_data["email"],
            first_name=validated_data["first_name"],
            last_name=validated_data["last_name"],
            mobile_number=validated_data.get("mobile_number"),
            password=validated_data["password"],
        )
        return user


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField(required=False)
    mobile_number = serializers.CharField(required=False)
    password = serializers.CharField(write_only=True, required=True)

    def validate(self, attrs):
        email = attrs.get("email")
        mobile_number = attrs.get("mobile_number")
        password = attrs.get("password")

        if not email and not mobile_number:
            raise serializers.ValidationError(
                'Must include either "email" or "mobile_number".'
            )

        user = None
        # if email:
        #     print('========================')
        #     data = User.objects.get(email=email)
        #     print(data.username, data.email)
        #     print(password)
        #     user = authenticate(
        #         request=self.context.get("request"),
        #         email=email,
        #         password=password,
        #     )
        if email:
            user = User.objects.filter(email=email).first()
            if user and not user.check_password(password):
                user = None
        elif mobile_number:
            user = User.objects.filter(mobile_number=mobile_number).first()
            if user and not user.check_password(password):
                user = None

        if not user:
            raise serializers.ValidationError("Invalid login credentials")

        attrs["user"] = user
        return attrs

    def get_tokens(self, user):
        refresh = RefreshToken.for_user(user)
        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }
