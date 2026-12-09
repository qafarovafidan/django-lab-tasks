from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import api_views, views

router = DefaultRouter()
router.register(r"faculties", api_views.FacultyViewSet)
router.register(r"courses", api_views.CourseViewSet)
router.register(r"students", api_views.StudentViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
]