# students/api_urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import StudentViewSet, SubjectViewSet, EnrollmentViewSet

router = DefaultRouter()
router.register(r"students", StudentViewSet)
router.register(r"subjects", SubjectViewSet)
router.register(r"enrollments", EnrollmentViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
