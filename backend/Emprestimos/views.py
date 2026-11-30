from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Emprestimos
from .serializers import EmprestimosSerializer

@api_view(['GET'])
def listar_emprestimos(request):
    Emprestimos = Emprestimos.objects.all()
    serializer = EmprestimosSerializer(Emprestimos, many=True)
    return Response(serializer.data)