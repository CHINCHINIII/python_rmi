# students/tests.py
from django.test import TestCase
from django.urls import reverse

from .models import Student, Subject, Enrollment


# Model Testing
# this section checks whether your database model behaves as expected in python
class StudentModelTest(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            student_number="2026-001",
            first_name="Ana",
            last_name="Santos",
            email="ana@email.com"
        )

    def test_student_creation(self):
        self.assertEqual(self.student.first_name, "Ana")
        self.assertEqual(self.student.get_full_name(), "Ana Santos")

    def test_student_str_method(self):
        self.assertEqual(str(self.student), "Ana Santos")


# Page & Navigation Testing
# This section tests if your website pages load correctly.
class EnrollmentViewTest(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            student_number="2026-001",
            first_name="Ana",
            last_name="Santos",
            email="ana@email.com"
        )

        self.subject = Subject.objects.create(
            code="IT101",
            title="Integrative Programming",
            units=3,
            capacity=1
        )

    def test_student_list_page(self):
        response = self.client.get(reverse("student_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ana")

    def test_student_detail_page(self):
        response = self.client.get(
            reverse("student_detail", args=[self.student.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.student.student_number)

    # Business Logic & Form Action Testing
    # this section tests your site's core rules (enrolling in a class and preventing duplicates)
    def test_successful_enrollment(self):
        # 1. Simulate submitting an enrollment form via POST
        response = self.client.post(
            reverse(
                "enroll_student",
                args=[self.student.id, self.subject.id]
            )
        )

        # 2. Status code 302 means a REDIRECT occurred (e.g., redirecting back to success page)
        self.assertEqual(response.status_code, 302)
        # 3. Verify an Enrollment record was actually created in the database
        self.assertEqual(Enrollment.objects.count(), 1)
        # 4. Fetch the latest subject data from the database to see changes
        self.subject.refresh_from_db()
        # 5. Verify the class capacity dropped from 1 to 0
        self.assertEqual(self.subject.capacity, 0)

    # Preventing Double Enrollment
    def test_duplicate_enrollment_is_rejected(self):
        # Manually create an existing enrollment first
        Enrollment.objects.create(
            student=self.student,
            subject=self.subject
        )

        # Try to enroll the exact same student in the same subject again
        response = self.client.post(
            reverse(
                "enroll_student",
                args=[self.student.id, self.subject.id]
            )
        )

        # Check the database STILL only has 1 enrollment record (duplicate blocked)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Enrollment.objects.count(), 1)
