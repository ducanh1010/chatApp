from rest_framework import serializers

class ConsumerLoginSerializer(serializers.Serializer):
    access_token = serializers.CharField()
    refresh_token = serializers.CharField()
    exp = serializers.CharField()
