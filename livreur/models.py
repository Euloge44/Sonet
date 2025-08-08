from django.db import models
from django.conf import settings

# Create your models here.


class CourierStats(models.Model):
    courier = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='courier_stats')
    deliveries_count = models.PositiveIntegerField(default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)

    def __str__(self) -> str:
        return f"Stats for {self.courier.username}"
