from django.urls import path
from .views import *

urlpatterns = [
    path('', TaskListView.as_view(), name="task_list"),
    path('task/new/', TaskCreateView.as_view(), name="task_create"),
    path('task/<int:pk>/edit/', TaskUpdateView.as_view(), name="task_update"),
    path('task/<int:pk>/delete/', TaskDeleteView.as_view(), name="task_delete"),
    path('task/<int:pk>/status/<str:new_status>/', change_task_status, name="change_status"),
]