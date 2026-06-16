from django.db.models import Sum
from analytics.models import TokenUsage
def token_summary_for_user(user):
    a=TokenUsage.objects.filter(user=user).aggregate(total=Sum("total_tokens"),cost=Sum("cost_usd")); return {"total_tokens":a["total"] or 0,"cost_usd":a["cost"] or 0}
