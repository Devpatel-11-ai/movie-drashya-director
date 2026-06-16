from celery import shared_task
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from studio.models import Project
from studio.services import ProjectService

@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True, max_retries=2)
def run_movie_production_task(self, project_id: int) -> dict:
    project=Project.objects.get(id=project_id)
    result=ProjectService.run_production(project)
    channel_layer=get_channel_layer()
    async_to_sync(channel_layer.group_send)(f"project_{project.id}", {"type":"production.update","payload":{"status":"ready","progress":100,"message":"Final production package ready."}})
    return result
