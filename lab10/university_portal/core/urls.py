from django.urls import path
from . import views

urlpatterns = [
    # Veb marşrutlar
    path('', views.StudentListView.as_view(), name='student_list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('students/add/', views.StudentCreateView.as_view(), name='add_student'),
    path('students/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='edit_student'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='delete_student'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # REST API marşrutları
    path('api/students/', views.StudentListCreateAPI.as_view(), name='api_student_list'),
    path('api/students/<int:pk>/', views.StudentRetrieveUpdateDestroyAPI.as_view(), name='api_student_detail'),
    path('api/faculties/', views.FacultyListCreateAPI.as_view(), name='api_faculty_list'),
    path('api/courses/', views.CourseListCreateAPI.as_view(), name='api_course_list'),
]