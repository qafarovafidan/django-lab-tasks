from rest_framework import viewsets
from .models import Course, Faculty, Student
from .serializers import CourseSerializer, FacultySerializer, StudentSerializer


class FacultyViewSet(viewsets.ModelViewSet):
    queryset = Faculty.objects.all().order_by("id")
    serializer_class = FacultySerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related("faculty").all().order_by("id")
    serializer_class = CourseSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.select_related("faculty").prefetch_related("courses").all().order_by("id")
    serializer_class = StudentSerializer