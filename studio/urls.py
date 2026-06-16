from django.urls import path

from studio import views

app_name = "studio"

urlpatterns = [
    path("", views.DashboardView.as_view(), name="dashboard"),
    path("new/", views.CreateProjectView.as_view(), name="new_project"),
    path("projects/", views.ProjectListView.as_view(), name="projects"),
    path("projects/<slug:slug>/", views.ProjectDetailView.as_view(), name="project_detail"),
    path("projects/<slug:slug>/workspace/", views.StudioWorkspaceView.as_view(), name="workspace"),
    path("projects/<slug:slug>/live/", views.LiveProductionView.as_view(), name="live_production"),
    path("projects/<slug:slug>/start/", views.StartProductionView.as_view(), name="start_production"),
    path("projects/<slug:slug>/status/", views.ProjectStatusView.as_view(), name="project_status"),
    path("projects/<slug:slug>/package/", views.ProductionPackageView.as_view(), name="production_package"),
]