from django.urls import path
from . import views

urlpatterns = [
    path('', views.deliveries, name='livreur_deliveries'),
    path('history/', views.history, name='livreur_history'),
]