from django.contrib.auth.models import User
from rest_framework import serializers

# Un serializador es algo que transforma los datos de un formato a otro, 
# en este caso de un objeto de Django a un formato JSON que se puede enviar 
# a través de una API al backend.

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user