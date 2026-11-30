from django.shortcuts import render
from django.http import HttpResponse

def verificacao(request):
    html = '<html lang="pt-br"><body>Verificação sucesso</body></html>'
    return HttpResponse(html)

def avaliacao(request):
    return render(request, "questionarios/index.html")