from django.db import models

class Empresa(models.Model):
    # o campo id é criado automaticamente
    nome = models.TextField()
    telefone = models.TextField(null=True)

