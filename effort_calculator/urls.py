from django.urls import path
from effort_calculator import views

urlpatterns = [
    path('', views.front_page, name='front_page'),
    path('task_overview/', views.task_overview, name='task_overview'),
    path('task_edit/', views.task_edit, name='task_edit'),
    path('task_list/', views.task_list, name='task_list'),
    path('bulk_edit/', views.bulk_edit, name='bulk_edit'),
    path('mark_complete/', views.mark_complete, name='mark_complete'),
    path('create_list/', views.create_list, name='create_list'),
    # path('task/edit/<int:task_id>/', views.edit_task, name='edit_task'),
    # path('task/delete/<int:task_id>/', views.delete_task, name='delete_task'),
]
