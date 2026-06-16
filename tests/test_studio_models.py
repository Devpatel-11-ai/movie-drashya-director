from accounts.models import User
from studio.services import ProjectService
def test_project_creation(db):
    u=User.objects.create_user(email="studio@example.com",username="studio",password="StrongPass123!"); p=ProjectService.create_project(owner=u,title="Drashya",idea="A cinema AI awakens."); assert p.owner==u
