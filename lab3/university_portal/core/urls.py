from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('tx-success/', views.transaction_success_demo, name='tx_success'),
    path('tx-rollback/', views.transaction_rollback_demo, name='tx_rollback'),
    path('reset/', views.reset_demo, name='reset_demo'),
]