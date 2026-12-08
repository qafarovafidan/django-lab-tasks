from django.contrib import admin
from .models import Faculty, Course, Student

admin.site.register(Faculty)
admin.site.register(Course)
admin.site.register(Student)