from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Emprestimos
from .serializers import EmprestimosSerializer

class EmprestimosViewSet(viewsets.ModelViewSet):
    queryset = Emprestimos.objects.all()
    serializer_class = EmprestimosSerializer

    @action(detail=False, methods=['get'])
    def pendentes(self, request):
        Emprestimos = Emprestimos.objects.filter(status='EMPRESTADO')
        serializer = self.get_serializer(Emprestimos, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def pagas(self, request):
        Emprestimos = Emprestimos.objects.filter(status='DEVOLVIDO')
        serializer = self.get_serializer(Emprestimos, many=True)
        return Response(serializer.data)