# students/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.student_list, name="student_list"),
    path("<int:student_id>/", views.student_detail, name="student_detail"),
    path(
        "<int:student_id>/enroll/<int:subject_id>/",
        views.enroll_student,
        name="enroll_student"
    ),
    path("weather/", views.weather_view, name="weather"),
]
