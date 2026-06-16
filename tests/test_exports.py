from accounts.models import User
from studio.exports.markdown_exporter import build_markdown
from studio.services import ProjectService
def test_markdown_export(db):
    u=User.objects.create_user(email="export@example.com",username="export",password="StrongPass123!"); p=ProjectService.create_project(owner=u,title="Export Film",idea="A story."); assert "# Export Film" in build_markdown(p)
