from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('haqqimizda/', views.about, name='about'),
    path('elaqe/', views.contact, name='contact'),
]