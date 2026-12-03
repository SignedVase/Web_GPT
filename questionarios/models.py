from datetime import timedelta
from django.db import models
from django.conf import settings
from django.utils import timezone


def segunda():
   data_local = timezone.localdate()
   primeiro_dia = data_local - timedelta(days=data_local.weekday())
   return primeiro_dia

class Pergunta(models.Model):
   enunciado = models.CharField(unique=True, max_length=150)
   ativa = models.BooleanField(default=True)
   ordem = models.PositiveIntegerField()
   min = models.IntegerField(default=1)
   max = models.IntegerField(default=10)
   dt_criacao = models.DateTimeField(auto_now_add=True)

   def __str__(self) -> str:
       return self.enunciado


class Avaliacao(models.Model):
   data = models.DateTimeField(auto_now_add=True)
   inicio_semana = models.DateField(default=segunda)
   usuario = models.ForeignKey(settings.AUTH_USER_MODEL , on_delete=models.PROTECT, related_name="avaliacoes")

   class Meta:
      constraints = [
         models.UniqueConstraint(
            fields=["usuario", "inicio_semana"],
            name="unique_avaliacao_semana_usuario"
         ),
      ]

   def __str__(self) -> str:
      return f"Avaliação realizada na semana do dia {self.inicio_semana} pelo {self.usuario.username}"



class Resposta(models.Model):
   pergunta = models.ForeignKey(
      Pergunta, on_delete=models.PROTECT, related_name="respostas"
   )
   nota = models.PositiveIntegerField()
   avaliacao = models.ForeignKey(
      Avaliacao, on_delete=models.CASCADE, related_name="respostas"
   )

   class Meta:
      constraints = [
         models.UniqueConstraint(
            fields=["pergunta", "avaliacao"],
            name="unique_pergunta_avaliacao"
         ),
      ]

   def __str__(self) -> str:
      return f"Resposta para a pergunta {self.pergunta} da avaliacao {self.avaliacao}"
