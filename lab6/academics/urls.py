from django.urls import path
from . import views

app_name = "academics"

urlpatterns = [
    path("", views.home_view, name="home"),
    path("students/", views.student_list_view, name="student_list"),
    path("students/add/", views.student_create_view, name="student_create"),
    path("students/<int:pk>/", views.student_detail_view, name="student_detail"),
    path("courses/", views.course_list_view, name="course_list"),
    path("courses/add/", views.course_create_view, name="course_create"),
]