from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('resources/', views.browse_resources, name='resources'),
    path('resources/<slug:slug>/', views.resource_detail, name='resource_detail'),
]