from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('userdetails', views.userdetails, name='userdetails'),
]