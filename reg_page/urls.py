from django.urls import path
from reg_page.views import (
    home1, studentlist, courselist, register, enrolledStudents,
    StudentListView, StudentDetailView
)

urlpatterns = [
    path('mainpage/', home1, name='home1'),
    path('studentlist/', studentlist, name='studentlist'),
    path('courselist/', courselist, name='courselist'),
    path('register/', register, name='register'),
    path('enrolledlist/', enrolledStudents, name='enrolledStudents'),
    path('student-list/', StudentListView.as_view(), name='student-list'),
    path('student-detail/<int:pk>/', StudentDetailView.as_view(), name='student-detail'),
]
