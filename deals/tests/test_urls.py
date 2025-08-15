from http import HTTPStatus

from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from deals.models import Task

User = get_user_model()


class TaskURLTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user_author = User.objects.create_user(username='author')
        cls.user_other = User.objects.create_user(username='other')
        cls.task = Task.objects.create(
            title='Тестовая задача',
            text='Тестовый текст',
            slug='test-task-slug',
            author=cls.user_author,
        )

    def setUp(self):
        self.guest_client = Client()
        self.author_client = Client()
        self.author_client.force_login(self.user_author)
        self.other_client = Client()
        self.other_client.force_login(self.user_other)

    def test_url_status_for_guest(self):
        """Проверка статусов URL для неавторизованного пользователя."""
        login_url = reverse('users:login')
        urls = {
            reverse('deals:home'): HTTPStatus.OK,
            reverse('deals:task_list'): HTTPStatus.FOUND, # Redirect
            reverse('deals:task_detail', args=[self.task.slug]): HTTPStatus.FOUND,
            reverse('deals:task_edit', args=[self.task.slug]): HTTPStatus.FOUND,
            reverse('deals:task_delete', args=[self.task.slug]): HTTPStatus.FOUND,
        }
        for url, expected_status in urls.items():
            with self.subTest(url=url):
                response = self.guest_client.get(url)
                self.assertEqual(response.status_code, expected_status)
                if expected_status == HTTPStatus.FOUND:
                    self.assertRedirects(response, f'{login_url}?next={url}')

    def test_url_status_for_author(self):
        """Проверка статусов URL для автора задачи."""
        urls = [
            reverse('deals:home'),
            reverse('deals:task_list'),
            reverse('deals:task_detail', args=[self.task.slug]),
            reverse('deals:task_edit', args=[self.task.slug]),
            reverse('deals:task_delete', args=[self.task.slug]),
        ]
        for url in urls:
            with self.subTest(url=url):
                response = self.author_client.get(url)
                self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_url_status_for_other_user(self):
        """Проверка статусов URL для другого авторизованного пользователя."""
        urls = {
            reverse('deals:task_detail', args=[self.task.slug]): HTTPStatus.NOT_FOUND,
            reverse('deals:task_edit', args=[self.task.slug]): HTTPStatus.NOT_FOUND,
            reverse('deals:task_delete', args=[self.task.slug]): HTTPStatus.NOT_FOUND,
        }
        for url, expected_status in urls.items():
            with self.subTest(url=url):
                response = self.other_client.get(url)
                self.assertEqual(response.status_code, expected_status)
