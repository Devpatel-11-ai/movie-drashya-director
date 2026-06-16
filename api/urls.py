from django.urls import include, path
from api.routers import router
from api.views import HealthCheckAPIView
app_name="api"
urlpatterns=[path("health/", HealthCheckAPIView.as_view(), name="health"), path("v1/", include(router.urls))]
