from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Livros
from .serializers import LivrosSerializer

@api_view(['GET'])
def listar_Livros(request):
    livros = Livros.objects.all()
    serializer = LivrosSerializer(Livros, many=True)
    return Response(serializer.data)
