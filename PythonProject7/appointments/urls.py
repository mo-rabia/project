from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor_list, name='doctor_list'),
    path('create/<int:doctor_id>/', views.create_appointment, name='create_appointment'),
    path('my/', views.appointment_list, name='appointment_list'),
    path('create/', views.appointment_create, name='appointment_create'),

]
