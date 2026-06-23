from django.urls import path
from . import views

urlpatterns = [
    path('add-leave/', views.addLeave, name='add-leave'),
    path('list-leave/', views.listLeave, name='list-leave'),
    path('edit-leave/<int:pk>/', views.editLeave, name='edit-leave'),
    path('delete-leave/<int:pk>/', views.deleteLeave, name='delete-leave'),
]
