from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from django.views.generic import DetailView, ListView, TemplateView
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from studio.forms import ProjectForm
from studio.models import PricingPlan, Project
from studio.repositories import ProjectRepository
from studio.selectors import dashboard_metrics
from studio.serializers import ProjectSerializer
from studio.services import ProjectService
from studio.tasks import run_movie_production_task

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name="dashboard/dashboard.html"
    def get_context_data(self, **kwargs):
        c=super().get_context_data(**kwargs); c["metrics"]=dashboard_metrics(self.request.user); c["projects"]=ProjectRepository.for_user(self.request.user)[:6]; return c

class ProjectListView(LoginRequiredMixin, ListView):
    template_name="dashboard/projects.html"; context_object_name="projects"
    def get_queryset(self): return ProjectRepository.for_user(self.request.user)

class ProjectDetailView(LoginRequiredMixin, DetailView):
    template_name="studio/project_detail.html"; context_object_name="project"
    def get_object(self): return ProjectRepository.get_for_user(self.request.user,self.kwargs["slug"])

class StudioWorkspaceView(ProjectDetailView): template_name="studio/movie_workspace.html"
class LiveProductionView(ProjectDetailView): template_name="studio/live_production.html"

class CreateProjectView(LoginRequiredMixin, View):
    template_name="studio/studio_home.html"
    def get(self, request): return render(request,self.template_name,{"form":ProjectForm()})
    def post(self, request):
        form=ProjectForm(request.POST)
        if form.is_valid():
            project=ProjectService.create_project(owner=request.user, **form.cleaned_data)
            messages.success(request,"Your AI Film Studio project has been created.")
            return redirect("studio:workspace", slug=project.slug)
        return render(request,self.template_name,{"form":form})

class StartProductionView(LoginRequiredMixin, View):
    def post(self, request, slug):
        project=get_object_or_404(Project,owner=request.user,slug=slug,is_deleted=False)
        project.status=Project.Status.GENERATING; project.current_stage="queued"; project.progress=5; project.save(update_fields=["status","current_stage","progress","updated_at"])
        run_movie_production_task.delay(project.id)
        messages.info(request,"AI production has started.")
        return redirect("studio:live_production", slug=project.slug)

class ProjectStatusView(LoginRequiredMixin, View):
    def get(self, request, slug):
        project=get_object_or_404(Project,owner=request.user,slug=slug,is_deleted=False)
        return JsonResponse({"status":project.status,"stage":project.current_stage,"progress":project.progress})

class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class=ProjectSerializer; permission_classes=[IsAuthenticated]
    def get_queryset(self): return ProjectRepository.for_user(self.request.user)
    def perform_create(self, serializer):
        serializer.instance=ProjectService.create_project(owner=self.request.user, **serializer.validated_data)
class ProductionPackageView(ProjectDetailView):
    template_name = "studio/production_package.html"

class LandingPageView(TemplateView):
    template_name = "landing.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["pricing_plans"] = PricingPlan.objects.filter(
            is_active=True
        ).order_by("sort_order")[:3]
        return context


class PricingPageView(TemplateView):
    template_name = "pricing.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["pricing_plans"] = PricingPlan.objects.filter(
            is_active=True
        ).order_by("sort_order")
        return context