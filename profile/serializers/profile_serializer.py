from rest_framework import serializers

class ProfileSerializer(serializers.Serializer):
    avatar = serializers.ImageField(required=False, allow_null=True)
    bio = serializers.CharField(required=False)
    phone = serializers.CharField(required=False)

    gender = serializers.ChoiceField(choices=[('M','Male'), ('F','Female'), ('O','Other'), ('P', 'Prefer not to say')], required=False)
    date_of_birth = serializers.DateField(required=False)
    location = serializers.CharField(required=False)