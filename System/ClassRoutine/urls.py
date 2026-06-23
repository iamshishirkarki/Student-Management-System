from django.urls import path
from . import views

urlpatterns = [
    path('add-routine/', views.addRoutine, name='add-routine'),
    path('list-routine/', views.listRoutine, name='list-routine'),
    path('edit-routine/<int:pk>/', views.editRoutine, name='edit-routine'),
    path('delete-routine/<int:pk>/', views.deleteRoutine, name='delete-routine'),
]
