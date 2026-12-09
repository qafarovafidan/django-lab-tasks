from django.urls import path
from . import views

app_name = "academics"

urlpatterns = [
    path("", views.home_view, name="home"),
    path("students/", views.student_list_view, name="student_list"),
    path("students/add/", views.student_create_view, name="student_create"),
    path("students/<int:pk>/", views.student_detail_view, name="student_detail"),
    path("students/<int:pk>/edit/", views.student_update_view, name="student_update"),
    path("students/<int:pk>/delete/", views.student_delete_view, name="student_delete"),
    path("courses/", views.course_list_view, name="course_list"),
    path("courses/add/", views.course_create_view, name="course_create"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]