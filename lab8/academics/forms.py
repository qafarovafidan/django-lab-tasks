from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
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


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=False)

    class Meta:
        model = User
        fields = ["username", "email"]