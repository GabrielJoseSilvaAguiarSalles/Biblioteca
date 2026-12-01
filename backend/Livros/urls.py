from django.urls import path

from .views import listar_livros

urlpatterns = [
    path('leitores/', listar_livros),
    path('livros/didaticos/', listar_livros_didaticos),
    path('livros/tecnicos/', listar_livros_tecnico),
     path('livros/ficcao/', listar_livros_ficcao),
]