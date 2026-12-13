from django.shortcuts import render

from django.contrib.auth.decorators import login_required

@login_required
def avaliacao(request):
    return render(request, "questionarios/index.html")
