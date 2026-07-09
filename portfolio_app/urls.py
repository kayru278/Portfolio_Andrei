from django.urls import path
from . import views

urlpatterns = [
    path('', views.personal_information, name='personal_information'),
    path('projects/', views.project_list, name='project_list'),
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
]