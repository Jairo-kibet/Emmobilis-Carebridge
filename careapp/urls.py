from django.urls import path
from careapp import views

urlpatterns = [
     path('', views.index, name='index'),
    path('starter/', views.starter, name='starter'),
    path('about/', views.about, name='about'),
    path('service/', views.service, name='service'),
    path('contact/', views.contact, name='contact'),
    path('apoint/', views.apoint, name='apoint'),           # Appointment form
    path('show/', views.show, name='show'),                 # List all appointments
    path('edit/<int:id>/', views.edit, name='edit'),        # Edit appointment
    path('delete/<int:id>/', views.delete, name='delete'),  # Delete appointment
]
