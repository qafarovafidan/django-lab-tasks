from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Course, Faculty, Student
from .serializers import CourseSerializer, FacultySerializer, StudentSerializer


class FacultyViewSet(viewsets.ModelViewSet):
    queryset = Faculty.objects.all().order_by("id")
    serializer_class = FacultySerializer
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_fields = ["code"]
    search_fields = ["name", "code"]
    ordering_fields = ["id", "name", "code"]


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related("faculty").all().order_by("id")
    serializer_class = CourseSerializer
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_fields = ["faculty", "credits"]
    search_fields = ["title", "faculty__name"]
    ordering_fields = ["id", "title", "credits"]


class StudentViewSet(viewsets.ModelViewSet):
    queryset = (
        Student.objects.select_related("faculty")
        .prefetch_related("courses")
        .all()
        .order_by("id")
    )
    serializer_class = StudentSerializer
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    filterset_fields = ["faculty", "gpa"]
    search_fields = ["full_name", "faculty__name", "courses__title"]
    ordering_fields = ["id", "full_name", "gpa"]

    @action(detail=False, methods=["get"])
    def top_students(self, request):
        min_gpa = request.query_params.get("min_gpa", "3.50")
        qs = self.get_queryset().filter(gpa__gte=min_gpa).order_by("-gpa")
        page = self.paginate_queryset(qs)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)