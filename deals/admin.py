from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Настройка админ-панели для модели Task.
    """
    list_display = (
        'title',
        'author',
        'status',
        'priority',
        'due_date',
        'created_at',
    )
    list_filter = ('status', 'priority', 'author', 'due_date')
    search_fields = ('title', 'text')
    readonly_fields = ('created_at', 'slug')
    fieldsets = (
        (None, {
            'fields': ('title', 'text', 'author')
        }),
        ('Детали', {
            'fields': ('status', 'priority', 'due_date', 'image')
        }),
        ('Системная информация', {
            'fields': ('slug', 'created_at'),
            'classes': ('collapse',)
        }),
    )
