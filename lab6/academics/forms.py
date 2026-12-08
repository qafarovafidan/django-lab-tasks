from django import forms
from .models import Course, Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["full_name", "gpa", "faculty", "courses"]
        widgets = {
            "courses": forms.CheckboxSelectMultiple,
        }


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "credits", "faculty"]