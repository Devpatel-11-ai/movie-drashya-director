from celery import shared_task
@shared_task
def notification_healthcheck(): return "notifications-ok"
