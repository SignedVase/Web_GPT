from django.contrib import admin
from .models import Pergunta, Avaliacao, Resposta

@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ("id", "usuario", "data", "inicio_semana")
    ordering = ("-inicio_semana",)
    list_filter = ("inicio_semana", "data",)
    search_fields = ("usuario__username",)

@admin.register(Pergunta)
class PerguntaAdmin(admin.ModelAdmin):
    list_display = ("id","enunciado", "ativa", "ordem")
    readonly_fields = ("id",)
    list_filter = ("ativa",)
    ordering = ("ordem",)
    search_fields = ("enunciado",)
    def get_readonly_fields(self, request, obj=None):
        campos = list(super().get_readonly_fields(request, obj))
        if obj:
            campos.extend(["enunciado"])
        return campos

@admin.register(Resposta)
class RespostaAdmin(admin.ModelAdmin):
    list_display = ("avaliacao__usuario", "pergunta", "nota", "avaliacao", "avaliacao__inicio_semana", "avaliacao__data", )
    list_filter = ("avaliacao__data", "avaliacao__inicio_semana",)
    search_fields = ("pergunta__enunciado", "avaliacao__usuario__username")