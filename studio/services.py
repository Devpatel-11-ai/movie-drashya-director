from django.db import transaction
from core.utils import safe_slug
from studio.ai.workflow import MovieProductionWorkflow
from studio.models import Project

class ProjectService:
    @staticmethod
    @transaction.atomic
    def create_project(*, owner, title: str, idea: str, genre: str="", language: str="English", target_audience: str="") -> Project:
        slug_base=safe_slug(title); slug=slug_base; counter=2
        while Project.objects.filter(owner=owner, slug=slug).exists():
            slug=f"{slug_base}-{counter}"; counter+=1
        return Project.objects.create(owner=owner,title=title,slug=slug,idea=idea,genre=genre,language=language,target_audience=target_audience)
    @staticmethod
    def run_production(project: Project) -> dict:
        return MovieProductionWorkflow(project).run()
