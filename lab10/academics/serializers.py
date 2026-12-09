from rest_framework import serializers
from .models import Course, Faculty, Student


class FacultySerializer(serializers.ModelSerializer):
    course_count = serializers.IntegerField(source="courses.count", read_only=True)
    student_count = serializers.IntegerField(source="students.count", read_only=True)

    class Meta:
        model = Faculty
        fields = ["id", "name", "code", "course_count", "student_count"]


class CourseSerializer(serializers.ModelSerializer):
    faculty_name = serializers.ReadOnlyField(source="faculty.name")

    class Meta:
        model = Course
        fields = ["id", "title", "credits", "faculty", "faculty_name"]


class StudentSerializer(serializers.ModelSerializer):
    faculty_name = serializers.ReadOnlyField(source="faculty.name")
    course_titles = serializers.SlugRelatedField(
        many=True, read_only=True, slug_field="title", source="courses"
    )

    class Meta:
        model = Student
        fields = [
            "id",
            "full_name",
            "gpa",
            "faculty",
            "faculty_name",
            "courses",
            "course_titles",
        ]