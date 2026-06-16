from django.db.models import Sum
def project_token_total(project): return project.agent_runs.aggregate(total=Sum("token_count"))["total"] or 0
