from studio.models import AgentRun, Project
def studio_report(): return {"projects":Project.objects.count(),"agent_runs":AgentRun.objects.count(),"ready_projects":Project.objects.filter(status=Project.Status.READY).count()}
