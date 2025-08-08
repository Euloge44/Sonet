from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu_manage, name='restaurant_menu_manage'),
    path('orders/', views.orders_manage, name='restaurant_orders_manage'),
]