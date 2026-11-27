# students/views.py
import requests
from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect

from .models import Student, Subject, Enrollment
from .services import get_weather


def student_list(request):
    students = Student.objects.all().order_by("last_name")
    return render(request, "students/student_list.html", {
        "students": students
    })


def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    enrollments = Enrollment.objects.filter(student=student)

    return render(request, "students/student_detail.html", {
        "student": student,
        "enrollments": enrollments,
    })


def enroll_student(request, student_id, subject_id):
    student = get_object_or_404(Student, id=student_id)
    subject = get_object_or_404(Subject, id=subject_id)

    if request.method == "POST":
        if Enrollment.objects.filter(student=student, subject=subject).exists():
            messages.warning(request, "Student is already enrolled.")
        elif subject.capacity <= 0:
            messages.error(request, "Subject is already full.")
        else:
            Enrollment.objects.create(student=student, subject=subject)
            subject.capacity -= 1
            subject.save()
            messages.success(request, "Enrollment successful.")

    return redirect("student_detail", student_id=student.id)


# Part 5: External API integration
def weather_view(request):
    try:
        data = get_weather("Butuan")
        return JsonResponse(data)
    except requests.RequestException:
        return JsonResponse(
            {"error": "Weather service is unavailable."},
            status=503
        )
