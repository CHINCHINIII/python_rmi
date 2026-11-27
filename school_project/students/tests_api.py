# students/tests_api.py
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Student


# SETUP: Preparing the Test Data
class StudentAPITest(APITestCase):
    def setUp(self):
        self.student = Student.objects.create(
            student_number="2026-001",
            first_name="Ana",
            last_name="Santos",
            email="ana@email.com"
        )
        # A user for authenticated (write) requests
        self.user = User.objects.create_user(
            username="tester",
            password="testpass123"
        )

    # Test 1: Fetching All Students
    # Tests if sending a GET request to the list endpoint returns an array containing all students.
    def test_get_student_list(self):
        # 1. Send a GET request to the API endpoint
        response = self.client.get("/api/students/")
        # 2. Check that the HTTP status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # 3. response.data is the parsed JSON list. Check that it contains exactly 1 item
        self.assertEqual(len(response.data), 1)

    # Creating a New Student (logged in)
    # Tests if sending new JSON payload to the API successfully saves a new student to the database
    def test_create_student(self):
        # 0. Log in first, because the API uses IsAuthenticatedOrReadOnly
        self.client.force_authenticate(user=self.user)

        # 1. Define the raw JSON payload to send
        data = {
            "student_number": "2026-002",
            "first_name": "Ben",
            "last_name": "Reyes",
            "email": "ben@email.com"
        }

        # 2. Send a POST request formatted as JSON
        response = self.client.post("/api/students/", data, format="json")

        # 3. Check for 201 Created status code (standard HTTP code for successful resource creation)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        # 4. Verify total students in DB increased from 1 to 2
        self.assertEqual(Student.objects.count(), 2)

    # Anonymous users are read-only: a POST without logging in is refused
    def test_create_student_anonymous_is_rejected(self):
        data = {
            "student_number": "2026-003",
            "first_name": "Carla",
            "last_name": "Cruz",
            "email": "carla@email.com"
        }
        response = self.client.post("/api/students/", data, format="json")

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Student.objects.count(), 1)

    def test_get_single_student(self):
        # 1. Send a GET request using the ID of the student created in setUp()
        response = self.client.get(
            f"/api/students/{self.student.id}/"
        )

        # 2. Verify status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # 3. Access JSON dictionary directly and verify the field matches
        self.assertEqual(response.data["student_number"], "2026-001")
