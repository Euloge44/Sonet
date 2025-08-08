from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.forms import ModelForm
from .models import RestaurantProfile, Plat
from client.models import Commande


class RestaurantProfileForm(ModelForm):
    class Meta:
        model = RestaurantProfile
        fields = ['nom_restaurant', 'banniere', 'adresse', 'description']


class PlatForm(ModelForm):
    class Meta:
        model = Plat
        fields = ['nom', 'description', 'prix', 'image', 'disponible']


@login_required
def dashboard(request):
    resto = getattr(request.user, 'restaurant_profile', None)
    commandes = Commande.objects.filter(restaurant=resto).order_by('-date_commande') if resto else []
    return render(request, 'restaurant/dashboard.html', {'restaurant': resto, 'commandes': commandes})


@login_required
def profil(request):
    try:
        resto = request.user.restaurant_profile
    except RestaurantProfile.DoesNotExist:
        resto = None
    if request.method == 'POST':
        form = RestaurantProfileForm(request.POST, request.FILES, instance=resto)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, 'Profil enregistré.')
            return redirect('restaurant:dashboard')
    else:
        form = RestaurantProfileForm(instance=resto)
    return render(request, 'restaurant/profil.html', {'form': form})


@login_required
def plats(request):
    resto = request.user.restaurant_profile
    items = Plat.objects.filter(restaurant=resto)
    return render(request, 'restaurant/plats.html', {'plats': items})


@login_required
def plat_new(request):
    resto = request.user.restaurant_profile
    if request.method == 'POST':
        form = PlatForm(request.POST, request.FILES)
        if form.is_valid():
            plat = form.save(commit=False)
            plat.restaurant = resto
            plat.save()
            messages.success(request, 'Plat créé.')
            return redirect('restaurant:plats')
    else:
        form = PlatForm()
    return render(request, 'restaurant/plat_form.html', {'form': form})


@login_required
def plat_edit(request, pk):
    resto = request.user.restaurant_profile
    plat = get_object_or_404(Plat, pk=pk, restaurant=resto)
    if request.method == 'POST':
        form = PlatForm(request.POST, request.FILES, instance=plat)
        if form.is_valid():
            form.save()
            messages.success(request, 'Plat mis à jour.')
            return redirect('restaurant:plats')
    else:
        form = PlatForm(instance=plat)
    return render(request, 'restaurant/plat_form.html', {'form': form})


@login_required
def plat_delete(request, pk):
    resto = request.user.restaurant_profile
    plat = get_object_or_404(Plat, pk=pk, restaurant=resto)
    plat.delete()
    messages.info(request, 'Plat supprimé.')
    return redirect('restaurant:plats')


@login_required
def commande_statut(request, pk, statut):
    resto = request.user.restaurant_profile
    from client.models import Commande
    commande = get_object_or_404(Commande, pk=pk, restaurant=resto)
    commande.statut = statut
    commande.save()
    messages.success(request, 'Statut mis à jour.')
    return redirect('restaurant:dashboard')
