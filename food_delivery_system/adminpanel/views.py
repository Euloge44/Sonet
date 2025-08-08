from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import SignupForm, LoginForm
from .models import CustomUser


def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST, request.FILES)
        if form.is_valid():
            user: CustomUser = form.save(commit=False)
            user.role = form.cleaned_data['role']
            # Admin signup only allowed for staff
            if user.role == CustomUser.Roles.ADMIN and not request.user.is_staff:
                messages.error(request, "Inscription admin non autorisée.")
                return redirect('signup')
            user.save()
            messages.success(request, 'Compte créé. Vous pouvez vous connecter.')
            return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'adminpanel/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('role_redirect')
    else:
        form = LoginForm()
    return render(request, 'adminpanel/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def role_redirect(request):
    role = request.user.role
    if role == CustomUser.Roles.CLIENT:
        return redirect('client:dashboard')
    if role == CustomUser.Roles.RESTAURANT:
        return redirect('restaurant:dashboard')
    if role == CustomUser.Roles.LIVREUR:
        return redirect('livreur:dashboard')
    return redirect('adminpanel:dashboard')


@login_required
def dashboard(request):
    return render(request, 'adminpanel/dashboard.html')
