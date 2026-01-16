from django.db import models


class Livros(models.Model):
    isbn = models.CharField(max_length=13)
    titulo = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)

    def __str__(self):
        return f'{self.isbn} - {self.titulo} - {self.genero}'

class Autores(models.Model):
     nome = models.CharField(max_length=100)
     email = models.EmailField()
     resumo = models.TextField()

     def __str__(self):
        return f'{self.nome} - {self.email} - {self.resumo}'


class Editores(models.Model):
     contato = models.CharField(max_length=100)
     cnpf = models.CharField(max_length=14)
     endereco = models.TextField()

     def __str__(self):
        return f'{self.contato} - {self.cnpf} - {self.endereco}'
