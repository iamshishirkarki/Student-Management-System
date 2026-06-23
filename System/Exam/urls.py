from django.urls import path
from . import views

urlpatterns = [
    path('add-exam/', views.addExam, name='add-exam'),
    path('list-exam/', views.listExam, name='list-exam'),
    path('edit-exam/<int:pk>/', views.editExam, name='edit-exam'),
    path('delete-exam/<int:pk>/', views.deleteExam, name='delete-exam'),
]
