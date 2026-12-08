from django.urls import path
from . import views

urlpatterns = [
    path("", views.sql_management_view, name="sql_management"),
]