from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CLIENT = 'client'
    ROLE_RESTAURANT = 'restaurant'
    ROLE_LIVREUR = 'livreur'

    ROLE_CHOICES = [
        (ROLE_CLIENT, 'Client'),
        (ROLE_RESTAURANT, 'Restaurant'),
        (ROLE_LIVREUR, 'Livreur'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=30, blank=True)

    def is_client(self) -> bool:
        return self.role == self.ROLE_CLIENT

    def is_restaurant(self) -> bool:
        return self.role == self.ROLE_RESTAURANT

    def is_livreur(self) -> bool:
        return self.role == self.ROLE_LIVREUR
