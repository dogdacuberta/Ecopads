from http.client import HTTPResponse
from urllib.request import HTTPRedirectHandler
from django.shortcuts import render
from .models import Mensagens
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
def index(request):
    if request.method == "POST":
        email = request.POST["email"]
        mensagem = request.POST["mensagem"]
        envio = Mensagens.objects.create(email=email, mensagem=mensagem)
        envio.save()
        return HttpResponseRedirect(reverse("index"))
    if request.method == "GET":
        return render(request, "steamm/index.html")



def show_error(request):
    return render(request, 'steamm/errojs.html')
    

