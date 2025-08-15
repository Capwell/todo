from django import forms

from .models import Task


class TaskCreateForm(forms.ModelForm):
    """Форма для создания и редактирования задачи."""
    class Meta:
        model = Task
        fields = ('title', 'text', 'image', 'status', 'priority', 'due_date')
        widgets = {
            'due_date': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d'
            ),
        }
