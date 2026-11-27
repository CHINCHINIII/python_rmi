# students/api_views.py
from rest_framework import viewsets, permissions
from .models import Student, Subject, Enrollment
from .serializers import (
    StudentSerializer,
    SubjectSerializer,
    EnrollmentSerializer,
)


# The following comments are the key attributes of ViewSet
class StudentViewSet(viewsets.ModelViewSet):
    # 1. WHAT data to query from the database
    queryset = Student.objects.all()
    # 2. WHICH serializer to use for JSON conversion
    serializer_class = StudentSerializer
    # 3. WHO is allowed to access/modify this data
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
