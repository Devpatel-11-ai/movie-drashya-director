from notifications.models import Notification
class NotificationService:
    @staticmethod
    def create(user,title,body="",level=Notification.Level.INFO,action_url=""):
        return Notification.objects.create(user=user,title=title,body=body,level=level,action_url=action_url)
