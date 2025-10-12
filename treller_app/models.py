from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Task(models.Model):
    STATUS_CHOICES = [
        ('todo', 'To do'),
        ('inwork', 'In work'), 
        ('completed', 'Completed'),
    ]
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    
    name = models.CharField(max_length=99)
    description = models.TextField()
    status = models.CharField(max_length=99, choices=STATUS_CHOICES, default='todo')
    priority = models.CharField(max_length=99, choices=PRIORITY_CHOICES, default='medium')
    tine_limit = models.DateField(null=True, blank=True)
    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    # Убрали created_at и updated_at чтобы избежать проблем с миграциями

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('task_list')

    def change_status(self, new_status):
        """Изменяет статус задачи"""
        self.status = new_status
        self.save()

    def get_status_display_class(self):
        """Возвращает CSS класс для статуса"""
        status_classes = {
            'todo': 'status-todo',
            'inwork': 'status-inwork', 
            'completed': 'status-completed'
        }
        return status_classes.get(self.status, '')

    class Meta:
        ordering = ['-id']  # Сортируем по ID вместо created_at

class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.author.username} on {self.task.name}'

    class Meta:
        ordering = ['created_at']