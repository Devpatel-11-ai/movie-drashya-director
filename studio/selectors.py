from studio.models import AgentRun, Project
def dashboard_metrics(user) -> dict:
    projects=Project.objects.filter(owner=user,is_deleted=False)
    return {"project_count":projects.count(),"ready_count":projects.filter(status=Project.Status.READY).count(),"generating_count":projects.filter(status=Project.Status.GENERATING).count(),"agent_runs":AgentRun.objects.filter(project__owner=user).count()}
