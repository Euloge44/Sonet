from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('register/admin/', views.register_admin_view, name='register_admin'),
    path('redirect/', views.role_redirect, name='role_redirect'),

    path('dashboard/client/', views.dashboard_client, name='dashboard_client'),
    path('dashboard/restaurant/', views.dashboard_restaurant, name='dashboard_restaurant'),
    path('dashboard/livreur/', views.dashboard_livreur, name='dashboard_livreur'),
    path('dashboard/admin/', views.dashboard_admin, name='dashboard_admin'),
]