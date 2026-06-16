from django.contrib.auth import get_user_model
from django.db.models import QuerySet
from studio.models import Project
User=get_user_model()
class ProjectRepository:
    @staticmethod
    def for_user(user: User) -> QuerySet[Project]:
        return Project.objects.filter(owner=user,is_deleted=False).select_related("owner")
    @staticmethod
    def get_for_user(user: User, slug: str) -> Project:
        return ProjectRepository.for_user(user).get(slug=slug)
