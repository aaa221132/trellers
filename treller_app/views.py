from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import *

class TaskListView(ListView):
    model = Task
    template_name = "treller_app/index.html"
    context_object_name = "tasks"

    def get_queryset(self):
        return Task.objects.all().order_by('status', '-id')  # ✅ Используем -id вместо -created_at

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    fields = ['name', 'description', 'priority', 'tine_limit']
    template_name = 'treller_app/task_form.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        form.instance.creator = self.request.user
        form.instance.status = 'todo'
        return super().form_valid(form)

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    fields = ['name', 'description', 'status', 'priority', 'tine_limit']
    template_name = 'treller_app/task_form.html'
    success_url = reverse_lazy('task_list')

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'treller_app/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

def change_task_status(request, pk, new_status):
    """Изменяет статус задачи"""
    if request.method == 'POST':
        task = get_object_or_404(Task, pk=pk)
        task.status = new_status
        task.save()
    return redirect('task_list')