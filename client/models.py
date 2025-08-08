from django.db import models
from django.conf import settings
from restaurant.models import Dish


class CartItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cart_items')
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    notes = models.CharField(max_length=255, blank=True)

    def __str__(self) -> str:
        return f"{self.quantity}x {self.dish.name} for {self.user.username}"
