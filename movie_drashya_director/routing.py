from __future__ import annotations
from channels.routing import URLRouter
from django.urls import path
from notifications.routing import websocket_urlpatterns as notification_ws
from studio.routing import websocket_urlpatterns as studio_ws

websocket_urlpatterns = [
    path("ws/studio/", URLRouter(studio_ws)),
    path("ws/notifications/", URLRouter(notification_ws)),
]
