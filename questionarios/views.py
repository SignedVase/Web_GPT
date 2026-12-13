from django.shortcuts import render
from django.shortcuts import get_object_or_404

from django.contrib.auth.decorators import login_required

from .models import Avaliacao


@login_required
def avaliacao(request):
    return render(request, "questionarios/index.html")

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