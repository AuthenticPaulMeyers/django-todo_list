from django.urls import path
from . import views


app_name = 'tasks'
urlpatterns = [
    path('tasks/', views.index, name='index'),
    path('create_task/', views.create_task, name='create_task'),
    path('<str:task>/', views.remove_task, name='remove_task')
]