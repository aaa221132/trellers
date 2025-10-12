from django.contrib import admin
from .models import Task
from .models import Comment

# Register your models here.
admin.site.register(Task)
admin.site.register(Comment)