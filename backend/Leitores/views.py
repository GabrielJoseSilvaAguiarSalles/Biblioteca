from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Leitores
from .serializers import LeitoresSerializer

@api_view(['GET'])
def listar_leitores(request):
    leitores = Leitores.objects.all()
    serializer = LeitoresSerializer(Leitores, many=True)
    return Response(serializer.data)