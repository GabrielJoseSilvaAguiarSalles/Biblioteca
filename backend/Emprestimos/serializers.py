from rest_framework import serializers
from .models import Emprestimos

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Emprestimos
        fields = ['data_emprestimo', 'data_devolucao', 'status', 'Leitores', 'Livros']