from django.contrib import admin
from analytics.models import SystemMetric, TokenUsage
@admin.register(TokenUsage)
class TokenUsageAdmin(admin.ModelAdmin): list_display=("user","provider","model_name","total_tokens","cost_usd","created_at"); list_filter=("provider","model_name")
@admin.register(SystemMetric)
class SystemMetricAdmin(admin.ModelAdmin): list_display=("key","value","created_at"); search_fields=("key",)
