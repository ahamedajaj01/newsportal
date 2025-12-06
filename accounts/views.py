from django.shortcuts import render, redirect
from .forms import RegistrationForm
from django.views import View
from django.contrib.auth import login

# Create your views here.

class RegisterView(View):
    def get(self,request):
        form = RegistrationForm()
        return render(request, "registration/register.html", {"form":form})
    
    def post(self,request):
        form = RegistrationForm(request.Post)
        if form.is_valid():
            user = form.save()

            return redirect("accounts:login")
        return render(request, "registration/register.html", {"form":form})
