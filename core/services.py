from django.conf import settings
from django.core.mail import send_mail

def send_system_email(subject: str, message: str, recipients: list[str]) -> int:
    return send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, recipients, fail_silently=False)
