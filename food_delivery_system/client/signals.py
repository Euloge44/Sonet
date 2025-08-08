from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Commande
from adminpanel.utils import send_notification_to_user


@receiver(post_save, sender=Commande)
def commande_post_save(sender, instance: Commande, created, **kwargs):
    client_user_id = instance.client.user.id
    resto_user_id = instance.restaurant.user.id
    data = {
        'commande_id': instance.id,
        'statut': instance.statut,
        'message': 'Commande créée' if created else f'Statut mis à jour: {instance.get_statut_display()}'
    }
    # Notify client and restaurant
    send_notification_to_user(client_user_id, data)
    send_notification_to_user(resto_user_id, data)
    # Notify livreur if assigned
    if instance.livreur:
        send_notification_to_user(instance.livreur.user.id, data)