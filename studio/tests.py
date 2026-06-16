from django.test import TestCase
from accounts.models import User
from studio.services import ProjectService
class ProjectTests(TestCase):
    def test_slug(self):
        u=User.objects.create_user(email="producer@example.com",username="producer",password="pass12345"); p=ProjectService.create_project(owner=u,title="My AI Film",idea="A future city learns to dream."); self.assertEqual(p.slug,"my-ai-film")
