from django.contrib import admin
from .models import Course, Faculty, Student


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ("code", "name")
    search_fields = ("code", "name")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "credits", "faculty")
    list_filter = ("faculty", "credits")
    search_fields = ("title",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("full_name", "faculty", "gpa")
    list_filter = ("faculty",)
    search_fields = ("full_name",)
    filter_horizontal = ("courses",)