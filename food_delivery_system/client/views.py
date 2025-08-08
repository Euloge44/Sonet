from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages

from restaurant.models import RestaurantProfile, Plat
from .models import ClientProfile, Commande


@login_required
def dashboard(request):
    total_commandes = Commande.objects.filter(client__user=request.user).count()
    total_depenses = Commande.objects.filter(client__user=request.user).aggregate(Sum('prix_total'))['prix_total__sum'] or 0
    return render(request, 'client/dashboard.html', {
        'total_commandes': total_commandes,
        'total_depenses': total_depenses,
    })


@login_required
def restaurants(request):
    restos = RestaurantProfile.objects.all()
    return render(request, 'client/restaurants.html', {'restaurants': restos})


@login_required
def menu(request, restaurant_id):
    resto = get_object_or_404(RestaurantProfile, id=restaurant_id)
    plats = resto.plats.all()
    return render(request, 'client/menu.html', {'restaurant': resto, 'plats': plats})


@login_required
def commander(request, plat_id):
    plat = get_object_or_404(Plat, id=plat_id, disponible=True)
    client_profile = getattr(request.user, 'client_profile', None)
    if client_profile is None:
        messages.error(request, "Complétez d'abord votre profil client.")
        return redirect('client:dashboard')
    if request.method == 'POST':
        quantite = int(request.POST.get('quantite', 1))
        perso = request.POST.get('personnalisation', '')
        prix_total = plat.prix * quantite
        cmd = Commande.objects.create(
            client=client_profile,
            restaurant=plat.restaurant,
            plat=plat,
            quantite=quantite,
            personnalisation=perso,
            prix_total=prix_total,
        )
        messages.success(request, 'Commande créée!')
        return redirect('client:dashboard')
    return render(request, 'client/commander.html', {'plat': plat})
