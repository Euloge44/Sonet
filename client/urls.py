from django.urls import path
from . import views

urlpatterns = [
    path('', views.explorer, name='client_explorer'),
    path('orders/', views.orders_history, name='client_orders_history'),
]