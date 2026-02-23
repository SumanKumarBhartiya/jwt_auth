from rest_framework import serializers

class UserSerializer(serializers.Serializer):

    email = serializers.CharField(max_length = 20)
    password = serializers.CharField(max_length = 20)