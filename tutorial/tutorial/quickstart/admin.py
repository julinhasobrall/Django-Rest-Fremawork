from django.contrib import admin
from .models import Livros, Autores, Editores   

# Register your models here.
admin.site.register(Livros)
admin.site.register(Autores)
admin.site.register(Editores)

