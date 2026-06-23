from django.urls import path
from . import views

urlpatterns = [
    path('add-subject/', views.addSubject, name='add-subject'),
    path('edit-subject/<slug:slug>/', views.editSubject, name='edit-subject'),
    path('list-subject/', views.listSubject, name='list-subject'),
    path('delete-subject/<slug:slug>/', views.deleteSubject, name='delete-subject'),
]
