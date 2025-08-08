from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser


class SignupForm(UserCreationForm):
    role = forms.ChoiceField(choices=CustomUser.Roles.choices, label='Rôle')

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'role', 'password1', 'password2', 'photo_profil', 'coordonnees')


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Nom d\'utilisateur')
    password = forms.CharField(widget=forms.PasswordInput, label='Mot de passe')