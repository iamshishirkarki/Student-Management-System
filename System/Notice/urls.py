from django.urls import path
from . import views

urlpatterns = [
    path('list-notice/', views.listNotice, name='list-notice'),
    path('add-notice/', views.addNotice, name='add-notice'),
    path('edit-notice/<slug:slug>/', views.editNotice, name='edit-notice'),
    path('delete-notice/<slug:slug>/', views.deleteNotice, name='delete-notice'),
]
