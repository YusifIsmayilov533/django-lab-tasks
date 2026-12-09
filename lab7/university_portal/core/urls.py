from django.urls import path
from . import views

urlpatterns = [
    path('', views.StudentListView.as_view(), name='student_list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('students/add/', views.StudentCreateView.as_view(), name='add_student'),
    path('students/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='edit_student'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='delete_student'),
    path('feedback/', views.feedback_view, name='feedback'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]