from django.urls import path
from . import views

urlpatterns = [
    path('', views.curriculum_home, name='curriculum'),
]