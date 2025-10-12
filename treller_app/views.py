from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout
from django.contrib import messages
from .models import *
from .forms import CommentForm


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Аккаунт {username} создан! Теперь можно войти.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'treller_app/register.html', {'form': form})

def custom_logout(request):
    logout(request)
    return redirect('task_list')

class TaskListView(ListView):
    model = Task
    template_name = "treller_app/index.html"
    context_object_name = "tasks"

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Task.objects.filter(creator=self.request.user).order_by('status', '-id')
        else:
            return Task.objects.none()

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

    def get_queryset(self):
        return Task.objects.filter(creator=self.request.user)

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'treller_app/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

    def get_queryset(self):
        return Task.objects.filter(creator=self.request.user)

class TaskDitailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = 'treller_app/task_detail.html'
    context_object_name = 'task'

    #def get_queryset(self):
    #    return Task.objects.filter(creator=self.request.user)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        
        return context
    
    def post(self, request, *args, **kwargs):
        Comment = CommentForm(request.POST)
        if Comment.is_valid():
            comment = Comment.save(commit=False)
            comment.author = request.user
            comment.task = self.get_object()
            comment.save()
            
            return redirect('task_ditail', pk=self.get_object().pk)
    
@login_required
def change_task_status(request, pk, new_status):
    task = get_object_or_404(Task, pk=pk, creator=request.user)
    if request.method == 'POST':
        task.status = new_status
        task.save()
    return redirect('task_list')