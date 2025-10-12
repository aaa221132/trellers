from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.TaskListView.as_view(), name="task_list"),
    path('task/new/', views.TaskCreateView.as_view(), name="task_create"),
    path('task/<int:pk>/edit/', views.TaskUpdateView.as_view(), name="task_update"),
    path('task/<int:pk>/delete/', views.TaskDeleteView.as_view(), name="task_delete"),
    path('task/<int:pk>/status/<str:new_status>/', views.change_task_status, name="change_status"),
    path('task/<int:pk>/', views.TaskDitailView.as_view(), name="task_ditail"),
    
    # Аутентификация
    path('login/', auth_views.LoginView.as_view(template_name='treller_app/login.html'), name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('register/', views.register, name='register'),


]