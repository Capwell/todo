from django.urls import path

from .views import (TaskCreateView, TaskDeleteView, TaskDetailView,
                    TaskListView, TaskUpdateView)

app_name = 'deals'

urlpatterns = [
    path('', TaskCreateView.as_view(), name='home'),
    path('tasks/', TaskListView.as_view(), name='task_list'),
    path('task/<slug:slug>/', TaskDetailView.as_view(), name='task_detail'),
    path('task/<slug:slug>/edit/', TaskUpdateView.as_view(), name='task_edit'),
    path('task/<slug:slug>/delete/', TaskDeleteView.as_view(), name='task_delete'),
]
