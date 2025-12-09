
from django.shortcuts import render
from homepage import views
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')
def login(request):
    return render(request, 'login.html')
def register(request):
    return render(request, 'register.html')
def dashboard(request):
    return render(request,"dashboard.html")


# Create your views here.
