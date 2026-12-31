from django.shortcuts import render 
from django.http import HttpResponse


def index(request):
    return render(request, 'index.html')

def questao(request):
    return render(request, 'questao.html')