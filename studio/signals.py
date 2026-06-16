from django.db.models.signals import post_save
from django.dispatch import receiver
from studio.models import ActivityLog, Project

@receiver(post_save, sender=Project)
def log_project_creation(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(user=instance.owner, project=instance, action="project.created", message=f"Project created: {instance.title}")
