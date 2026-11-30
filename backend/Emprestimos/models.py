from django.db import models
from Leitores.models import Leitores
from Livros.models import Livros

class Emprestimos(models.Model):
    STATUS_CHOICES = [
        ('EMPRESTADO','Emprestado'),
        ('Devolvido','Devolvido'),
    ]
    data_emprestimo = models.DateTimeField(auto_now_add=True)
    data_devolucao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    Leitores = models.ForeignKey(Leitores,on_delete=models.CASCADE)
    Livros = models.ForeignKey(Livros,on_delete=models.CASCADE)

def __str__(self):
    return self.nome
