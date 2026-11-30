from rest_framework import serializers
from .models import Livros

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livros
        fields = ['titulo', 'genero', 'autor', 'ano_publicacao']