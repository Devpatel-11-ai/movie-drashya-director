
from __future__ import annotations
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from studio.views import LandingPageView, PricingPageView

admin.site.site_header = "Movie Drashya Director Admin"
admin.site.site_title = "Movie Drashya Director"
admin.site.index_title = "AI Film Studio Control Center — Designed & Developed by Dev Patel"

urlpatterns = [
    path("", LandingPageView.as_view(), name="landing"),
    path("about/", TemplateView.as_view(template_name="about.html"), name="about"),
    path("pricing/", PricingPageView.as_view(), name="pricing"),
    path("privacy/", TemplateView.as_view(template_name="privacy.html"), name="privacy"),
    path("terms/", TemplateView.as_view(template_name="terms.html"), name="terms"),
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("studio/", include("studio.urls")),
    path("analytics/", include("analytics.urls")),
    path("api/", include("api.urls")),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
] + (static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) if settings.DEBUG else [])
