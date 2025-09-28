from django.shortcuts import render
from django.views.generic import ListView
from .models import *
# Create your views here.
class TaskListView(ListView):
    model = Task
    template_name = "treller_app/index.html"
    context_object_name = "tasks"