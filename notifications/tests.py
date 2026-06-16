from django.test import TestCase
from accounts.models import User
from notifications.services import NotificationService
class NotificationTests(TestCase):
    def test_create(self):
        u=User.objects.create_user(email="notify@example.com",username="notify",password="pass12345"); n=NotificationService.create(u,"Ready"); self.assertEqual(n.title,"Ready")
