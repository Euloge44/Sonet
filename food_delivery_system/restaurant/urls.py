from django.urls import path
from . import views

app_name = 'restaurant'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profil/', views.profil, name='profil'),
    path('plats/', views.plats, name='plats'),
    path('plats/new/', views.plat_new, name='plat_new'),
    path('plats/<int:pk>/edit/', views.plat_edit, name='plat_edit'),
    path('plats/<int:pk>/delete/', views.plat_delete, name='plat_delete'),
    path('commande/<int:pk>/statut/<str:statut>/', views.commande_statut, name='commande_statut'),
]