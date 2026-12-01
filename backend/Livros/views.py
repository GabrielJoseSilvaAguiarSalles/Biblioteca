from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Livros
from .serializers import LivrosSerializer

@api_view(['GET'])
def listar_Livros(request):
    livros = Livros.objects.all()
    serializer = LivrosSerializer(Livros, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def listar_livros_ficcao(request):
    livros = Livros.objects.filter(status='FICCAO')
    serializer = LivrosSerializer(livros, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def listar_livros_tecnico(request):
    livros = Livros.objects.filter(status='TECNICO')
    serializer = LivrosSerializer(livros, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def listar_livros_didatico(request):
    livros = Livros.objects.filter(status='DIDATICO')
    serializer = LivrosSerializer(livros, many=True)
    return Response(serializer.data)