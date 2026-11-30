from django.db import models

class Livros(models.Model):

    GENERO_CHOICES = [
        ('FICCAO','Ficcao'),
        ('TECNICO','Tecnico'),
        ('DIDATICO', "Didatico")
    ]
    titulo = models.CharField(max_length=150)
    genero = models.CharField(max_length=10, choices=GENERO_CHOICES)
    autor = models.CharField(max_length=100)
    ano_publicacao =  models.DecimalField(max_digits=10,decimal_places=2)

def __str__(self):
    return f"{self.nome} ({self.tipo})"
