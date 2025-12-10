from django.shortcuts import render
from django.http import HttpResponse   # ← you forgot this import

# Create your views here.
def home(request):   # better use lowercase
    return render(request,"index.html")
def Contact(request):
    return render(request,"contact.html")
def About(request):
    return render(request,"about.html")