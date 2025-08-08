from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from client.models import Commande
from .models import LivreurProfile


@login_required
def dashboard(request):
    profile = getattr(request.user, 'livreur_profile', None)
    en_cours = Commande.objects.filter(livreur=profile).exclude(statut=Commande.Statuts.LIVREE).count() if profile else 0
    livrees = Commande.objects.filter(livreur=profile, statut=Commande.Statuts.LIVREE).count() if profile else 0
    return render(request, 'livreur/dashboard.html', {'en_cours': en_cours, 'livrees': livrees})


@login_required
def disponibles(request):
    commandes = Commande.objects.filter(statut=Commande.Statuts.PRETE, livreur__isnull=True)
    return render(request, 'livreur/disponibles.html', {'commandes': commandes})


@login_required
def accepter(request, pk):
    profile = request.user.livreur_profile
    commande = get_object_or_404(Commande, pk=pk, statut=Commande.Statuts.PRETE, livreur__isnull=True)
    commande.livreur = profile
    commande.statut = Commande.Statuts.EN_LIVRAISON
    commande.save()
    messages.success(request, 'Commande acceptée.')
    return redirect('livreur:dashboard')


@login_required
def livree(request, pk):
    profile = request.user.livreur_profile
    commande = get_object_or_404(Commande, pk=pk, livreur=profile)
    commande.statut = Commande.Statuts.LIVREE
    commande.save()
    messages.success(request, 'Commande livrée.')
    return redirect('livreur:dashboard')
