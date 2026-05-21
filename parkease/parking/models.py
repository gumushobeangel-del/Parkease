from django.db import models
from django.utils import timezone



# Create your models here.
class Vehicle(models.Model):
    driver_name = models.CharField(max_length=50)
    vehicle_type = models.CharField(max_length=20)
    number_plate = models.CharField(max_length=20, unique=True)
    vehicle_model = models.CharField(max_length=50)
    color = models.CharField(max_length=20)
    phone_number = models.CharField(max_length=15)
    nin_number = models.CharField(max_length=20)
    arrival_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.driver_name} - {self.number_plate}"
    
class ParkingSession(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE)
    receipt_number = models.CharField(max_length=20, unique=True)
    fee = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
        return f"{self.vehicle} - {self.parking_spot}"

class SignOut(models.Model):
    parking_session = models.OneToOneField(ParkingSession, on_delete=models.CASCADE)
    reciever_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=15)
    gender = models.CharField(max_length=10)
    nin_number = models.CharField(max_length=20)
    signed_out_at = models.DateTimeField(auto_now_add=True)

def __str__(self):  
        return f"{self.parking_session} - {self.reciever_name}"

class ParkingRate(models.Model):
    vehicle_type = models.CharField(max_length=20, unique=True)
    day_rate = models.DecimalField(max_digits=10, decimal_places=2)
    night_rate = models.DecimalField(max_digits=10, decimal_places=2)
    short_rate = models.DecimalField(max_digits=10, decimal_places=2)

def __str__(self):
        return f"{self.vehicle_type} - Day: {self.day_rate}, Night: {self.night_rate}, Short: {self.short_rate}"





    

    

