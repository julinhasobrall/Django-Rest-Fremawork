from rest_framework import serializers
from .models import Autores, Livros, Editores


class LivrosSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Livros
        fields = ['id', 'isbn', 'titulo', 'genero']

class AutoresSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Autores
        fields = ['id', 'nome', 'email', 'resumo']

class EditoresSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Editores
        fields = ['id', 'contato', 'cnpf', 'endereco']  
