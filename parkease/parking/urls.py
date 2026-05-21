from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_vehicle, name='register_vehicle'),
    path('vehicles/', views.vehicle_list, name='vehicle_list'),

]