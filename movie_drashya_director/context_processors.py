from __future__ import annotations
from django.conf import settings

def brand_context(request):
    return {
        "BRAND_NAME": "Movie Drashya Director",
        "BRAND_TAGLINE": "Where Imagination Becomes Cinema Through AI.",
        "OWNER_NAME": "Dev Patel",
        "CREDIT_LINE": "Designed & Developed by Dev Patel",
        "SITE_URL": settings.SITE_URL,
    }
