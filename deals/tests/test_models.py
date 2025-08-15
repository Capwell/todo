from django.contrib.auth import get_user_model
from django.test import TestCase

from deals.models import Task

User = get_user_model()


class TaskModelTest(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = User.objects.create_user(username='model_tester')
        cls.task = Task.objects.create(
            title='Ж' * 50,  # Slug should be 'zh'*50, length 100
            text='Тестовый текст',
            author=cls.user,
        )

    def test_model_has_correct_object_name(self):
        """Проверяем, что у модели корректно работает __str__."""
        self.assertEqual(str(self.task), self.task.title)

    def test_verbose_name(self):
        """verbose_name в полях совпадает с ожидаемым."""
        field_verboses = {
            'title': 'Заголовок',
            'text': 'Текст',
            'slug': 'Адрес для страницы с задачей',
            'image': 'Картинка',
            'author': 'Автор',
            'status': 'Статус',
            'priority': 'Приоритет',
            'due_date': 'Срок выполнения',
            'created_at': 'Дата создания',
        }
        for field, expected_value in field_verboses.items():
            with self.subTest(field=field):
                self.assertEqual(
                    self.task._meta.get_field(field).verbose_name, expected_value)

    def test_slug_generation(self):
        """Проверяется автоматическая генерация slug."""
        expected_slug = 'zh' * 50
        self.assertEqual(self.task.slug, expected_slug)

    def test_meta_verbose_names(self):
        """Проверяем verbose_name в Meta классе."""
        self.assertEqual(self.task._meta.verbose_name, 'Задача')
        self.assertEqual(self.task._meta.verbose_name_plural, 'Задачи')
