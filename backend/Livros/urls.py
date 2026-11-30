from django.urls import path

from .views import listar_livros

urlpatterns = [
    path('leitores/', listar_livros),
]