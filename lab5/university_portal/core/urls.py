from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('feedback/', views.feedback_view, name='feedback'),
]