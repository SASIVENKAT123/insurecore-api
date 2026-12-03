from django.contrib.auth.models import User

from django.contrib.auth.password_validation import validate_password

from django.core.exceptions import ValidationError as DjangoValidationError


from rest_framework import serializers

class ResgisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only = True,
        required=True
    )
    class Meta:
        model = User
        fields = ['username','email','password']

    def validate_email(self,value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "This email is already registered"
            )
        return value

    def validate_password(self,value):
        try:
            validate_password(value)
        except DjangoValidationError as error:
            raise serializers.ValidationError(error.messages)

        return value

    def create(self,validated_data):
        return User.objects.create_user(**validated_data)