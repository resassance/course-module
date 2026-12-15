from django.test import TestCase

from .models import Course, CourseEnrollment, CourseRequest, User


class CourseApiTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.course = Course.objects.create(title="Linear algebra")

    def test_readme_endpoints(self):
        for path in ("/api/", "/api/last/", f"/api/{self.course.pk}/"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json()["status"], "success")

    def test_auditor_request_and_teacher_approval(self):
        auditor = User.objects.create_user(username="guest", role="auditor")
        teacher = User.objects.create_user(username="tutor", role="teacher")
        self.client.force_login(auditor)
        response = self.client.post(f"/api/{self.course.pk}/requests/", {})
        self.assertEqual(response.status_code, 201)
        request = CourseRequest.objects.get(course=self.course, auditor_id=auditor)
        self.assertEqual(request.status, "pending")

        self.client.force_login(teacher)
        response = self.client.patch(
            f"/api/requests/{request.pk}/",
            {"status": "approved"},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        request.refresh_from_db()
        self.assertEqual(request.status, "approved")
        self.assertTrue(CourseEnrollment.objects.filter(
            course=self.course, student_id=auditor
        ).exists())

    def test_duplicate_request_and_unknown_course(self):
        auditor = User.objects.create_user(username="reader", role="auditor")
        self.client.force_login(auditor)
        CourseRequest.objects.create(course=self.course, auditor_id=auditor)
        self.assertEqual(self.client.post(f"/api/{self.course.pk}/requests/").status_code, 400)
        self.assertEqual(self.client.post("/api/999/requests/").status_code, 404)
        self.assertEqual(CourseRequest.objects.count(), 1)
