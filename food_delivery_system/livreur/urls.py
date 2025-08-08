from django.urls import path
from . import views

app_name = 'livreur'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('disponibles/', views.disponibles, name='disponibles'),
    path('accepter/<int:pk>/', views.accepter, name='accepter'),
    path('livree/<int:pk>/', views.livree, name='livree'),
]