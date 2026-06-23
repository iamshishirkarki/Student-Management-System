from django.urls import path
from . import views

urlpatterns = [
    path('add-holiday/', views.addHoliday, name='add-holiday'),
    path('list-holiday/', views.listHoliday, name='list-holiday'),
    path('edit-holiday/<int:pk>/', views.editHoliday, name='edit-holiday'),
    path('delete-holiday/<int:pk>/', views.deleteHoliday, name='delete-holiday'),
]
