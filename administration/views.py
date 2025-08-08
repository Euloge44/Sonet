from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import UserRegisterForm, AdminRegisterForm, LoginForm
from .models import User


def home(request):
    if request.user.is_authenticated:
        return redirect('role_redirect')
    return render(request, 'administration/home.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('role_redirect')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        messages.success(request, 'Connexion réussie.')
        return redirect('role_redirect')
    return render(request, 'administration/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'Déconnexion réussie.')
    return redirect('login')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('role_redirect')
    form = UserRegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user: User = form.save(commit=False)
        user.is_active = True
        user.save()
        messages.success(request, 'Inscription réussie. Vous pouvez vous connecter.')
        return redirect('login')
    return render(request, 'administration/register.html', {'form': form})


def register_admin_view(request):
    if request.user.is_authenticated:
        return redirect('role_redirect')
    form = AdminRegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user: User = form.save(commit=False)
        user.is_staff = True
        user.is_superuser = True
        user.role = User.ROLE_RESTAURANT  # role pseudo pour admin interne
        user.save()
        messages.success(request, 'Compte admin créé. Vous pouvez vous connecter.')
        return redirect('login')
    return render(request, 'administration/register_admin.html', {'form': form})


@login_required
def role_redirect(request):
    user: User = request.user
    if user.is_superuser or user.is_staff:
        return redirect('dashboard_admin')
    if user.is_client():
        return redirect('dashboard_client')
    if user.is_restaurant():
        return redirect('dashboard_restaurant')
    if user.is_livreur():
        return redirect('dashboard_livreur')
    messages.warning(request, "Rôle inconnu, redirection vers l'accueil.")
    return redirect('home')


@login_required
def dashboard_client(request):
    return render(request, 'administration/dashboard_client.html')


@login_required
def dashboard_restaurant(request):
    return render(request, 'administration/dashboard_restaurant.html')


@login_required
def dashboard_livreur(request):
    return render(request, 'administration/dashboard_livreur.html')


@login_required
def dashboard_admin(request):
    return render(request, 'administration/dashboard_admin.html')
