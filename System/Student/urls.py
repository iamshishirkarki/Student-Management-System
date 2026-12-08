from django.urls import path
from . import views

urlpatterns = [
    path('add-student/', views.addStudent, name='add-student'),
    path('edit-student/<slug:slug>/', views.editStudent, name='edit-student'),
    path('list-student/', views.listStudent, name='list-student'),
    path('view-student/<slug:slug>', views.viewStudent, name='student-details'),
    path('delete-data/<slug:slug>/', views.deleteData, name='delete-data'),
    path('delete-registered-student/<int:user_id>/', views.deleteRegisteredStudent, name='delete-registered-student'),
    path('student-dashboard/', views.studentDashboard, name='student-dashboard'),
]