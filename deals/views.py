from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models.query import QuerySet
from django.forms.models import BaseModelForm
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import (CreateView, DeleteView, DetailView, ListView,
                                  UpdateView)

from .forms import TaskCreateForm
from .models import Task


class TaskCreateView(LoginRequiredMixin, CreateView):
    """Представление для создания нового задания."""
    template_name = 'deals/home.html'
    form_class = TaskCreateForm
    success_url = reverse_lazy('deals:task_list')

    def form_valid(self, form: BaseModelForm) -> HttpResponse:
        """
        Присваивает текущего пользователя в качестве автора задания.
        """
        form.instance.author = self.request.user
        return super().form_valid(form)


class TaskListView(LoginRequiredMixin, ListView):
    """Представление для отображения списка заданий пользователя."""
    model = Task
    template_name = 'deals/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self) -> QuerySet:
        """Возвращает QuerySet с задачами только текущего пользователя."""
        return Task.objects.filter(author=self.request.user)


class TaskDetailView(LoginRequiredMixin, DetailView):
    """Представление для детального просмотра одного задания."""
    model = Task
    template_name = 'deals/task_detail.html'
    context_object_name = 'task'

    def get_queryset(self) -> QuerySet:
        """
        Возвращает QuerySet, позволяя доступ только к задачам
        текущего пользователя.
        """
        return Task.objects.filter(author=self.request.user)


class TaskUpdateView(LoginRequiredMixin, UpdateView):
    """Представление для редактирования существующего задания."""
    model = Task
    form_class = TaskCreateForm
    template_name = 'deals/task_form.html'
    success_url = reverse_lazy('deals:task_list')

    def get_queryset(self) -> QuerySet:
        """
        Возвращает QuerySet, позволяя редактирование только задач
        текущего пользователя.
        """
        return Task.objects.filter(author=self.request.user)


class TaskDeleteView(LoginRequiredMixin, DeleteView):
    """Представление для удаления задания."""
    model = Task
    template_name = 'deals/task_confirm_delete.html'
    success_url = reverse_lazy('deals:task_list')
    context_object_name = 'task'

    def get_queryset(self) -> QuerySet:
        """
        Возвращает QuerySet, позволяя удаление только задач
        текущего пользователя.
        """
        return Task.objects.filter(author=self.request.user)
