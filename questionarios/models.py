from django.db import models


class Pergunta(models.Model):
   enunciado = models.CharField(unique=True, max_length=150)
   ativa = models.BooleanField(default=True)
   ordem = models.PositiveIntegerField()
   min = models.IntegerField(default=1)
   max = models.IntegerField(default=10)
   dt_criacao = models.DateTimeField(auto_now_add=True)

   def __str__(self) -> str:
       return self.enunciado