from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Course, Faculty, Student


class AcademicsAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="password123")
        self.client.force_authenticate(user=self.user)

        self.fac_it = Faculty.objects.create(name="Information Technologies", code="IT")
        self.fac_eng = Faculty.objects.create(name="Engineering", code="ENG")

        self.course_py = Course.objects.create(
            title="Python Programming", credits=5, faculty=self.fac_it
        )
        self.course_net = Course.objects.create(
            title="Computer Networks", credits=4, faculty=self.fac_eng
        )

        self.student_1 = Student.objects.create(
            full_name="Aysel Mammadova", gpa=3.85, faculty=self.fac_it
        )
        self.student_1.courses.add(self.course_py)

        self.student_2 = Student.objects.create(
            full_name="Murad Aliyev", gpa=2.90, faculty=self.fac_eng
        )
        self.student_2.courses.add(self.course_net)

    def test_list_students_paginated(self):
        url = reverse("student-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("results", response.data)
        self.assertEqual(response.data["count"], 2)

    def test_search_and_filter_courses(self):
        url = reverse("course-list")
        response = self.client.get(url, {"search": "Python", "faculty": self.fac_it.id})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["title"], "Python Programming")

    def test_ordering_students_by_gpa_desc(self):
        url = reverse("student-list")
        response = self.client.get(url, {"ordering": "-gpa"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        results = response.data["results"]
        self.assertEqual(results[0]["full_name"], "Aysel Mammadova")

    def test_top_students_custom_action(self):
        url = reverse("student-top-students")
        response = self.client.get(url, {"min_gpa": "3.50"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["full_name"], "Aysel Mammadova")