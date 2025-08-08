"""
ASGI config for food_delivery_system project with Django Channels.
"""
import os
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.core.asgi import get_asgi_application
from django.urls import path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'food_delivery_system.settings')

django_asgi_app = get_asgi_application()

# Lazy import to avoid app registry issues
from adminpanel import consumers as adminpanel_consumers

websocket_urlpatterns = [
    path('ws/notifications/', adminpanel_consumers.NotificationsConsumer.as_asgi()),
]

application = ProtocolTypeRouter({
    'http': django_asgi_app,
    'websocket': AuthMiddlewareStack(
        URLRouter(websocket_urlpatterns)
    ),
})
