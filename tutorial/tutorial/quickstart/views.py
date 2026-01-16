from rest_framework import permissions, viewsets
from .models import Livros, Autores, Editores
from .serializers import LivrosSerializer, AutoresSerializer, EditoresSerializer


class LivrosViewSet(viewsets.ModelViewSet):
    queryset = Livros.objects.all()
    serializer_class = LivrosSerializer
    #permission_classes = [permissions.IsAuthenticated]

class AutoresViewSet(viewsets.ModelViewSet):
    queryset = Autores.objects.all()
    serializer_class = AutoresSerializer

class EditoresViewSet(viewsets.ModelViewSet):
    queryset = Editores.objects.all()
    serializer_class = EditoresSerializer   