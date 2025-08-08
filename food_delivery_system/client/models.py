from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _
from restaurant.models import RestaurantProfile, Plat


class ClientProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='client_profile')
    adresse_livraison = models.CharField(max_length=255)
    telephone = models.CharField(max_length=50)

    def __str__(self) -> str:
        return f"Client: {self.user.username}"


class Commande(models.Model):
    class Statuts(models.TextChoices):
        EN_ATTENTE = 'en_attente', _('En attente')
        EN_PREPARATION = 'en_preparation', _('En préparation')
        PRETE = 'prete', _('Prête')
        EN_LIVRAISON = 'en_livraison', _('En livraison')
        LIVREE = 'livree', _('Livrée')

    client = models.ForeignKey(ClientProfile, on_delete=models.CASCADE, related_name='commandes')
    restaurant = models.ForeignKey(RestaurantProfile, on_delete=models.CASCADE, related_name='commandes')
    plat = models.ForeignKey(Plat, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)
    personnalisation = models.TextField(blank=True, null=True)
    prix_total = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(max_length=20, choices=Statuts.choices, default=Statuts.EN_ATTENTE)
    date_commande = models.DateTimeField(auto_now_add=True)
    livreur = models.ForeignKey('livreur.LivreurProfile', on_delete=models.SET_NULL, null=True, blank=True, related_name='livraisons')

    def __str__(self) -> str:
        return f"Commande #{self.id} - {self.client.user.username}"
