from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctor/login/', views.doctor_login, name='doctor_login'),
    path('doctor/logout/', views.doctor_logout, name='doctor_logout'),
    path('patient/', views.patient_form, name='patient_form'),
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('update/<int:id>/', views.update_appointment, name='update'),
    path('delete/<int:id>/', views.delete_appointment, name='delete'),
    path('dashboard/',views.doctor_dashboard,name='dashboard'),
    path('api/appointments/', views.api_appointments, name='api_appointments'),
    path('api/book/', views.api_book, name='api_book'),
    path('api/delete/<int:id>/', views.api_delete, name='api_delete'),
]