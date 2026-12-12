from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from .forms import RegisterForm, LoginForm, PasswordResetRequestForm, PasswordResetConfirmForm, ProfileForm
from .models import Profile
from NeiroSlopTerest.models import Pin
import random
from django.core.mail import send_mail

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

def password_reset(request):
    if request.method == "POST":
        form = PasswordResetRequestForm(request.POST)
        if form.is_valid():
            login_val = form.cleaned_data["login"]
            user = User.objects.filter(email=login_val).first() or User.objects.filter(username=login_val).first()

            if user is not None:
                code = str(random.randint(100000, 999999))
                request.session["reset_code"] = code
                request.session["reset_user_id"] = user.id

                send_mail(
                    "Password Reset Code",
                    f"Your password reset code: {code}",
                    None,
                    [user.email],
                )
                return redirect("password_reset_confirm")
            else:
                form.add_error("login", "Пользователь с таким именем или email не найден")
    else:
        form = PasswordResetRequestForm()

    return render(request, "users/password_reset.html", {"form": form})


def password_reset_confirm(request):
    user_id = request.session.get("reset_user_id")
    saved_code = request.session.get("reset_code")

    if not user_id or not saved_code:
        return redirect("password_reset")

    if request.method == "POST":
        form = PasswordResetConfirmForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data["code"]
            new_password = form.cleaned_data["new_password"]

            if code != saved_code:
                form.add_error("code", "Неверный код подтверждения")
            else:
                user = User.objects.get(id=user_id)
                user.set_password(new_password)
                user.save()
                del request.session["reset_code"]
                del request.session["reset_user_id"]
                return redirect("login")
    else:
        form = PasswordResetConfirmForm()

    return render(request, "users/password_reset.html", {"form": form})

def profile(request):
    if not request.user.is_authenticated:
        return redirect("login")

    user_profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            new_name = form.cleaned_data["name"]
            new_email = form.cleaned_data["email"]
            new_avatar = form.cleaned_data["avatar"]

            if User.objects.filter(username=new_name).exclude(id=request.user.id).exists():
                form.add_error("name", "Пользователь с таким именем уже существует")
            else:
                request.user.username = new_name
                request.user.email = new_email
                request.user.save()

                if new_avatar:
                    user_profile.avatar = new_avatar
                    user_profile.save()

                return redirect("profile")
    else:
        form = ProfileForm(initial={
            "name": request.user.username,
            "email": request.user.email,
        })

    return render(request, "users/profile.html", {
        "form": form,
        "profile": user_profile
    })

def user_profile(request, username):
    target_user = User.objects.filter(username=username).first()
    if not target_user:
        return redirect("index")

    user_profile = Profile.objects.filter(user=target_user).first()
    user_pins = Pin.objects.filter(author=target_user)

    return render(request, "users/user_profile.html", {
        "target_user": target_user,
        "profile": user_profile,
        "pins": user_pins,
    })