from django.urls import path
from studio.consumers import ProductionConsumer
websocket_urlpatterns=[path("production/<int:project_id>/", ProductionConsumer.as_asgi(), name="production_ws")]
