from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.patient_list, name='patient_list'),
    path('add/', views.add_patient, name='add_patient'),
    path('detail/<int:pk>/', views.patient_detail, name='patient_detail'),
    path('delete/<int:pk>/', views.delete_patient, name='delete_patient'),
    path('delete-all/', views.delete_all_patients, name='delete_all_patients'),
]
