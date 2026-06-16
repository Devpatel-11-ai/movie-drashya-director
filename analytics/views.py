from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from analytics.services import token_summary_for_user
class AnalyticsView(LoginRequiredMixin, TemplateView):
    template_name="dashboard/analytics.html"
    def get_context_data(self,**kwargs):
        c=super().get_context_data(**kwargs); c["token_summary"]=token_summary_for_user(self.request.user); return c
