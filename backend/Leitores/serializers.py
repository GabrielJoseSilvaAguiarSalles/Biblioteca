from rest_framework import serializers
from .models import Leitores

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leitores
        fields = ['nome', 'email', 'senha', 'data_cadastro']