from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CourseForm, StudentForm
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
    query = request.GET.get("q", "").strip()
    students = Student.objects.select_related("faculty").prefetch_related("courses").order_by("-gpa")
    if query:
        students = students.filter(
            Q(full_name__icontains=query) | Q(faculty__name__icontains=query)
        )
    return render(
        request,
        "academics/student_list.html",
        {"students": students, "query": query},
    )


def student_detail_view(request, pk):
    student = get_object_or_404(
        Student.objects.select_related("faculty").prefetch_related("courses"),
        pk=pk,
    )
    return render(request, "academics/student_detail.html", {"student": student})


def student_create_view(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            return redirect("academics:student_detail", pk=student.pk)
    else:
        form = StudentForm()
    return render(request, "academics/student_form.html", {"form": form, "mode": "create"})


def student_update_view(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("academics:student_detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(
        request,
        "academics/student_form.html",
        {"form": form, "mode": "update", "student": student},
    )


def student_delete_view(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect("academics:student_list")
    return render(request, "academics/student_confirm_delete.html", {"student": student})


def course_list_view(request):
    courses = Course.objects.select_related("faculty").order_by("title")
    return render(request, "academics/course_list.html", {"courses": courses})


def course_create_view(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("academics:course_list")
    else:
        form = CourseForm()
    return render(request, "academics/course_form.html", {"form": form})