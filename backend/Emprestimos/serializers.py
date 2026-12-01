from rest_framework import serializers
from .models import Emprestimos

class EmprestimosSerializer(serializers.ModelSerializer):
    Leitores_nome = serializers.CharField(source='leitores.nome', read_only=True)
    Emprestimos_nome = serializers.CharField(source='emprestimos.nome', read_only=True)
    class Meta:
        model = Emprestimos
        fields = [
            'data_emprestimo', 'data_devolucao', 'status', 'Leitores', 'Livros',
        ]
    def validate_valor(self, valor):
        if valor <= 0:
            raise serializers.ValidationError('O valor precisa ser maior que zero.')
        return valor