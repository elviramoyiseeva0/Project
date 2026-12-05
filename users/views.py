from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from .forms import RegisterForm, LoginForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            if User.objects.filter(username=name).exists():
                form.add_error("name", "Пользователь с таким именем уже существует")
            else:
                User.objects.create_user(username=name, email=email, password=password)
                return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "users/register.html", {"form": form})


def login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            login_val = form.cleaned_data["login"]
            password = form.cleaned_data["password"]

            user_by_email = User.objects.filter(email=login_val).first()
            username = user_by_email.username if user_by_email else login_val

            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth_login(request, user)
                return redirect("index")
            else:
                form.add_error("login", "Неверный логин/email или пароль")
    else:
        form = LoginForm()

    return render(request, "users/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("index")