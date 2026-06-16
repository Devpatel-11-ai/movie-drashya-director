from __future__ import annotations
from django.contrib.auth.models import AbstractUser
from django.db import models
from accounts.managers import UserManager
from core.models import TimeStampedModel

class User(AbstractUser):
    class Role(models.TextChoices):
        PRODUCER="producer","Producer"; CREATOR="creator","Creator"; STAFF="staff","Staff"; ADMIN="admin","Admin"
    email=models.EmailField(unique=True, db_index=True)
    full_name=models.CharField(max_length=150, blank=True)
    role=models.CharField(max_length=20, choices=Role.choices, default=Role.PRODUCER)
    company_name=models.CharField(max_length=120, blank=True)
    avatar=models.ImageField(upload_to="avatars/", blank=True, null=True)
    is_verified=models.BooleanField(default=False)
    USERNAME_FIELD="email"
    REQUIRED_FIELDS=["username"]
    objects=UserManager()
    class Meta:
        ordering=("email",)
        indexes=[models.Index(fields=["email","role"])]
    def __str__(self): return self.full_name or self.email

class Profile(TimeStampedModel):
    user=models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    bio=models.TextField(blank=True)
    website=models.URLField(blank=True)
    location=models.CharField(max_length=120, blank=True)
    preferred_ai_provider=models.CharField(max_length=40, default="local")
    monthly_token_limit=models.PositiveIntegerField(default=100000)
    used_tokens_this_month=models.PositiveIntegerField(default=0)
    def __str__(self): return f"Profile: {self.user.email}"
