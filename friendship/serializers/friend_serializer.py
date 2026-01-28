from rest_framework import serializers
from account.consumer.models.consumer import Consumer

class UserBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consumer
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class FriendshipSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    username = serializers.CharField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    email = serializers.EmailField()
    status = serializers.CharField(required=False)

class SendFriendRequestSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()

class FriendshipStatusSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    status = serializers.CharField()