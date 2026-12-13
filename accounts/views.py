from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

from .form import UserLoginForm, UserRegisterForm

# Create your views here.


def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = User.objects.create_user(cd["username"], cd["email"], cd["password"])
            user.first_name = cd["first_name"]
            user.last_name = cd["last_name"]
            user.save()
            messages.success(request, "You have been registered successfully!")
            return redirect("home")

    else:
        form = UserRegisterForm()
    return render(request, "register.html", {"form": form})


def login_user(request):
    if request.method == "POST":
        form = UserLoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(
                request, username=cd["username"], password=cd["password"]
            )

            if user is not None:
                login(request, user)
                messages.success(request, "logged in successfully!")
                return redirect("home")
            else:
                messages.error(request, "Invalid username or password!")
    else:
        form = UserLoginForm()
    return render(request, "login.html", {"form": form})

def logout_user(request):
    logout(request)
    messages.success(request, "Logout Successfull!")
    return redirect("home")