from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone
from pytils.translit import slugify

from . import constants

User = get_user_model()


class Task(models.Model):
    """Модель для хранения задач."""
    title = models.CharField(
        'Заголовок',
        max_length=100,
        help_text='Дайте короткое название задаче'
    )
    text = models.TextField(
        'Текст',
        help_text='Опишите суть задачи'
    )
    slug = models.SlugField(
        'Адрес для страницы с задачей',
        max_length=100,
        unique=True,
        blank=True,
        help_text=('Укажите адрес для страницы задачи. Используйте только '
                   'латиницу, цифры, дефисы и знаки подчёркивания')
    )
    image = models.ImageField(
        'Картинка',
        upload_to='tasks/',
        blank=True,
        null=True,
        help_text='Загрузите картинку'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name='Автор',
        null=True
    )
    status = models.CharField(
        'Статус',
        max_length=20,
        choices=constants.STATUS_CHOICES,
        default=constants.STATUS_NEW
    )
    priority = models.CharField(
        'Приоритет',
        max_length=20,
        choices=constants.PRIORITY_CHOICES,
        default=constants.PRIORITY_MEDIUM
    )
    due_date = models.DateTimeField(
        'Срок выполнения',
        null=True,
        blank=True,
        help_text='Укажите срок выполнения задачи'
    )
    created_at = models.DateTimeField(
        'Дата создания',
        default=timezone.now
    )

    class Meta:
        ordering = ('-created_at',)
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs) -> None:
        """
        Переопределение метода save.
        Если поле slug не заполнено, оно генерируется из поля title.
        """
        if not self.slug:
            self.slug = slugify(self.title)[:100]
        super().save(*args, **kwargs)
