from rest_framework.routers import DefaultRouter
from studio.views import ProjectViewSet
router=DefaultRouter(); router.register("projects", ProjectViewSet, basename="project")
