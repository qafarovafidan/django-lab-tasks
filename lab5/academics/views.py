from django.db.models import Count
from django.shortcuts import get_object_or_404, render
from .models import Course, Faculty, Student


def home_view(request):
    context = {
        "faculty_count": Faculty.objects.count(),
        "course_count": Course.objects.count(),
        "student_count": Student.objects.count(),
        "faculties": Faculty.objects.annotate(
            student_total=Count("students", distinct=True),
            course_total=Count("courses", distinct=True),
        ),
    }
    return render(request, "academics/home.html", context)


def student_list_view(request):
    students = Student.objects.select_related("faculty").prefetch_related("courses").order_by("-gpa")
    return render(request, "academics/student_list.html", {"students": students})


def student_detail_view(request, pk):
    student = get_object_or_404(
        Student.objects.select_related("faculty").prefetch_related("courses"),
        pk=pk,
    )
    return render(request, "academics/student_detail.html", {"student": student})


def course_list_view(request):
    courses = Course.objects.select_related("faculty").order_by("title")
    return render(request, "academics/course_list.html", {"courses": courses})