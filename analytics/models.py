from django.conf import settings
from django.db import models
from core.models import TimeStampedModel
class TokenUsage(TimeStampedModel):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="token_usage"); provider=models.CharField(max_length=60); model_name=models.CharField(max_length=100,blank=True); prompt_tokens=models.PositiveIntegerField(default=0); completion_tokens=models.PositiveIntegerField(default=0); total_tokens=models.PositiveIntegerField(default=0); cost_usd=models.DecimalField(max_digits=10,decimal_places=4,default=0)
class SystemMetric(TimeStampedModel):
    key=models.CharField(max_length=120,db_index=True); value=models.DecimalField(max_digits=16,decimal_places=4); metadata=models.JSONField(default=dict,blank=True)
