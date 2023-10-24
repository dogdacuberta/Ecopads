from django.db import models

# Create your models here.
class Mensagens(models.Model):
    email = models.CharField(max_length=999)
    mensagem = models.CharField(max_length=999)