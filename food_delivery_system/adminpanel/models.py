from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class CustomUser(AbstractUser):
    class Roles(models.TextChoices):
        CLIENT = 'client', _('Client')
        RESTAURANT = 'restaurant', _('Restaurant')
        LIVREUR = 'livreur', _('Livreur')
        ADMIN = 'admin', _('Admin')

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.CLIENT)
    photo_profil = models.ImageField(upload_to='profiles/', blank=True, null=True)
    coordonnees = models.TextField(blank=True, null=True)

    def __str__(self) -> str:
        return f"{self.username} ({self.role})"


class Notification(models.Model):
    utilisateur = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    lu = models.BooleanField(default=False)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self) -> str:
        return f"Notif to {self.utilisateur.username}: {self.message[:30]}"
