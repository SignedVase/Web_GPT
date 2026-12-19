from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect

from django.views.decorators.http import require_http_methods

from django.http import HttpResponse

from django.contrib.auth.decorators import login_required

from django.db import transaction, IntegrityError

from .models import Pergunta, segunda, Avaliacao, Resposta


@require_http_methods(["GET", "POST"])
@login_required
def avaliacao(request):
    perguntas = Pergunta.objects.filter(ativa=True).order_by("ordem", "id")
    if request.method == "GET":

        context = {
            "perguntas":perguntas
        }

        return render(request, "questionarios/index.html", context)

    else:
        if perguntas.exists():
            notas = {}
            for pergunta in perguntas:
                valor = request.POST.get(f"nota_{pergunta.id}")

                try:
                    nota = int(valor)

                    if pergunta.max >= nota >= pergunta.min:
                        notas[pergunta.id] = nota

                    else:
                        return HttpResponse("Erro ao enviar os dados: Valor diferente do permitido.", status=400)

                except (TypeError, ValueError):
                    return HttpResponse("Erro ao enviar os dados: Valor não é Inteiro.", status=400)

            seg = segunda()

            aval_teste = Avaliacao.objects.filter(inicio_semana=seg, usuario=request.user)

            if not aval_teste.exists():
                try:

                    with transaction.atomic():
                        aval_nova = Avaliacao.objects.create(
                            usuario=request.user,
                            inicio_semana=seg
                        )

                        for pergunta_nota_id, nota in notas.items():
                            Resposta.objects.create(
                                pergunta_id=pergunta_nota_id,
                                nota=nota,
                                avaliacao=aval_nova
                            )
                except (IntegrityError, ValueError) as e:
                    return HttpResponse(f"Falha ao gravar dados no banco de dados", status=500)

            else:
                return HttpResponse(f"Falha ao criar avaliação: Avaliação já cadastrada para {request.user.username} durante essa semana", status=409)

            return redirect("avaliacoes")

        else:
            return HttpResponse("Erro ao enviar os dados: Não existem perguntas ativas.", status=400)





@login_required
def avaliacoes(request):
    aval_auth = request.user.avaliacoes.all().order_by("-inicio_semana")

    context = {
        "aval_auth" : aval_auth
    }

    return render(request, "avaliacoes/index.html", context)

@login_required
def aval_especifica(request, id):
    aval_auth = request.user.avaliacoes.all()
    aval_detalhe = get_object_or_404(aval_auth, pk=id)

    context = {
        "aval_detalhe": aval_detalhe
    }

    return render(request, "avaliacoes/especifica.html", context)