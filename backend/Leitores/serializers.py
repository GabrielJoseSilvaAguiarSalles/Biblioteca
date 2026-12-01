from rest_framework import serializers
from .models import Leitores

class LeitoresSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leitores
        fields = ['nome', 'email', 'senha', 'data_cadastro']
        extra_kwargs = {
            'senha': {'write_only': True},
        }
