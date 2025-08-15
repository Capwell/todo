from django.contrib.auth import get_user_model
from django.test import TestCase

from deals.forms import TaskCreateForm
from deals.models import Task

User = get_user_model()


class TaskFormTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = User.objects.create_user(username='form_tester')

    def test_create_task_form_valid(self):
        """Форма с корректными данными проходит валидацию."""
        form_data = {
            'title': 'Тестовый заголовок',
            'text': 'Тестовый текст',
            'status': 'new',
            'priority': 'medium',
        }
        form = TaskCreateForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_form_fields(self):
        """Поля формы соответствуют ожидаемым."""
        form = TaskCreateForm()
        expected_fields = ['title', 'text', 'image', 'status', 'priority', 'due_date']
        self.assertCountEqual(form.fields.keys(), expected_fields)
