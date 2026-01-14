from rest_framework import serializers
from account.consumer.models.consumer import Consumer

class RegisterRequestSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, data):
        #confirm_password
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError(
                "Passwords don't match"
            )

        if Consumer.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError(
                "Username is already registered"
            )

        if Consumer.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError(
                "Email is already registered"
            )

        return data
