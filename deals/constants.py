# deals/constants.py

STATUS_NEW = 'new'
STATUS_IN_PROGRESS = 'in_progress'
STATUS_DONE = 'done'
STATUS_CHOICES = [
    (STATUS_NEW, 'Новая'),
    (STATUS_IN_PROGRESS, 'В процессе'),
    (STATUS_DONE, 'Завершена'),
]

PRIORITY_LOW = 'low'
PRIORITY_MEDIUM = 'medium'
PRIORITY_HIGH = 'high'
PRIORITY_CHOICES = [
    (PRIORITY_LOW, 'Низкий'),
    (PRIORITY_MEDIUM, 'Средний'),
    (PRIORITY_HIGH, 'Высокий'),
]
