from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import UserDetails
from django.views import View

# Create your views here.
def home(request):
    return HttpResponse("Hello World")

def userdetails(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        UserDetails.objects.create(
            first_name=first_name,
            email=email,
            password=password
        )

        return redirect("home") 

    return render(request, "userdetails.html")