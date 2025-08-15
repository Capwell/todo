from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from deals.models import Task

User = get_user_model()


class TaskViewsTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Создаем двух пользователей
        cls.user_one = User.objects.create_user(username='user_one')
        cls.user_two = User.objects.create_user(username='user_two')

        # Создаем одну задачу для первого пользователя
        cls.task_one = Task.objects.create(
            title='Задача первого пользователя',
            text='Текст задачи',
            slug='task-one-slug',
            author=cls.user_one,
        )

    def setUp(self):
        # Создаем клиенты для каждого пользователя
        self.client_one = Client()
        self.client_one.force_login(self.user_one)

        self.client_two = Client()
        self.client_two.force_login(self.user_two)

    def test_pages_use_correct_template(self):
        """URL-адрес использует соответствующий шаблон."""
        templates_pages_names = {
            'deals/home.html': reverse('deals:home'),
            'deals/task_list.html': reverse('deals:task_list'),
            'deals/task_detail.html': reverse(
                'deals:task_detail', kwargs={'slug': self.task_one.slug}
            ),
            'deals/task_form.html': reverse(
                'deals:task_edit', kwargs={'slug': self.task_one.slug}
            ),
            'deals/task_confirm_delete.html': reverse(
                'deals:task_delete', kwargs={'slug': self.task_one.slug}
            ),
        }
        for template, reverse_name in templates_pages_names.items():
            with self.subTest(template=template):
                response = self.client_one.get(reverse_name)
                self.assertTemplateUsed(response, template)

    def test_task_list_page_shows_only_user_tasks(self):
        """В списке задач отображаются только задачи текущего пользователя."""
        response = self.client_one.get(reverse('deals:task_list'))
        self.assertEqual(len(response.context['tasks']), 1)
        self.assertEqual(response.context['tasks'][0], self.task_one)

        # Проверяем, что у второго пользователя список задач пуст
        response = self.client_two.get(reverse('deals:task_list'))
        self.assertEqual(len(response.context['tasks']), 0)

    def test_task_detail_page_accessible_by_author(self):
        """Страница задачи доступна ее автору."""
        response = self.client_one.get(
            reverse('deals:task_detail', kwargs={'slug': self.task_one.slug})
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['task'], self.task_one)

    def test_task_detail_page_not_accessible_by_other_user(self):
        """Страница задачи недоступна другому пользователю (404)."""
        response = self.client_two.get(
            reverse('deals:task_detail', kwargs={'slug': self.task_one.slug})
        )
        self.assertEqual(response.status_code, 404)

    def test_task_create_view(self):
        """Валидная форма создает задачу."""
        tasks_count = Task.objects.count()
        form_data = {
            'title': 'Новая задача',
            'text': 'Текст новой задачи',
        }
        response = self.client_two.post(
            reverse('deals:home'),
            data=form_data,
            follow=True
        )
        self.assertRedirects(response, reverse('deals:task_list'))
        self.assertEqual(Task.objects.count(), tasks_count + 1)

        new_task = Task.objects.latest('created_at')
        self.assertEqual(new_task.title, form_data['title'])
        self.assertEqual(new_task.author, self.user_two)

    def test_task_edit_view(self):
        """Автор может редактировать свою задачу."""
        form_data = {
            'title': 'Обновленный заголовок',
            'text': 'Обновленный текст',
        }
        response = self.client_one.post(
            reverse('deals:task_edit', kwargs={'slug': self.task_one.slug}),
            data=form_data,
            follow=True
        )
        self.assertRedirects(response, reverse('deals:task_list'))
        self.task_one.refresh_from_db()
        self.assertEqual(self.task_one.title, form_data['title'])

    def test_task_edit_not_accessible_by_other_user(self):
        """Другой пользователь не может редактировать чужую задачу."""
        form_data = {'title': 'Попытка взлома'}
        response = self.client_two.post(
            reverse('deals:task_edit', kwargs={'slug': self.task_one.slug}),
            data=form_data,
            follow=True
        )
        self.assertEqual(response.status_code, 404)
        self.task_one.refresh_from_db()
        self.assertNotEqual(self.task_one.title, form_data['title'])
