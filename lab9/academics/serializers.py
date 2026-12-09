from rest_framework import serializers
from .models import Course, Faculty, Student


class FacultySerializer(serializers.ModelSerializer):
    class Meta:
        model = Faculty
        fields = ["id", "name", "code"]


class CourseSerializer(serializers.ModelSerializer):
    faculty_name = serializers.ReadOnlyField(source="faculty.name")

    class Meta:
        model = Course
        fields = ["id", "title", "credits", "faculty", "faculty_name"]


class StudentSerializer(serializers.ModelSerializer):
    faculty_name = serializers.ReadOnlyField(source="faculty.name")

    class Meta:
        model = Student
        fields = ["id", "full_name", "gpa", "faculty", "faculty_name", "courses"]