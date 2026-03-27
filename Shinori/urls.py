from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/',            views.dashboard,   name='dashboard'),
    path('add-task/',             views.add_task,    name='add_task'),
    path('toggle-task/<int:pk>/', views.toggle_task, name='toggle_task'),
    path('delete-task/<int:pk>/', views.delete_task, name='delete_task'),
]


