from django.test import TestCase
from accounts.models import User
class UserTests(TestCase):
    def test_profile_created(self):
        u=User.objects.create_user(email="dev@example.com", username="dev", password="pass12345"); self.assertTrue(hasattr(u,"profile"))
