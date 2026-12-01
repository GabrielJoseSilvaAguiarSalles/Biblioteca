from rest_framework import serializers
from .models import Livros

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livros
        fields = ['titulo', 'genero', 'autor', 'ano_publicacao']

@api_view(['GET'])
def listar_transacoes_pendentes(request):
    transacoes = Transacao.objects.filter(status='PENDENTE')
    serializer = TransacaoSerializer(transacoes, many=True)
    return Response(serializer.data)