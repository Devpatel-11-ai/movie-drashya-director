from django.conf import settings
from django.db import models
from core.models import TimeStampedModel
class Notification(TimeStampedModel):
    class Level(models.TextChoices): INFO="info","Info"; SUCCESS="success","Success"; WARNING="warning","Warning"; ERROR="error","Error"
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="notifications"); title=models.CharField(max_length=160); body=models.TextField(blank=True); level=models.CharField(max_length=20,choices=Level.choices,default=Level.INFO); is_read=models.BooleanField(default=False,db_index=True); action_url=models.URLField(blank=True)
    def __str__(self): return self.title
