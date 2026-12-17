from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('api/tasks/', views.task_list_create, name='task_list_create'),
    path('api/tasks/<int:task_id>/complete/', views.complete_task, name='complete_task'),
]
