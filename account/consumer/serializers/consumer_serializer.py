from rest_framework import serializers

from account.consumer.models.consumer import Consumer


class ConsumerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consumer
        exclude = ("password",)
        read_only_fields = ("created_at",)