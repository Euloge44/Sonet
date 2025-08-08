from django.urls import path
from . import views

app_name = 'client'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('restaurants/', views.restaurants, name='restaurants'),
    path('menu/<int:restaurant_id>/', views.menu, name='menu'),
    path('commander/<int:plat_id>/', views.commander, name='commander'),
]