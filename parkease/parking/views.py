import uuid
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib import messages
from .forms import VehicleForm
from .models import Vehicle, ParkingSession, SignOut, ParkingRate


def home(request):
    return HttpResponse("Welcome to ParkEase!")

def index(request):
    return render(request, 'index.html')


def register_vehicle(request):
    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            vehicle = form.save()
            ParkingSession.objects.create(
                vehicle=vehicle,
                receipt_number=f"PKE-{uuid.uuid4().hex[:8].upper()}",
                status='active'
            )
            messages.success(request, f"Vehicle {vehicle.number_plate} registered successfully!")
            return redirect('vehicle_list')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = VehicleForm()

    return render(request, 'parking/register_vehicle.html', {'form': form})


def vehicle_list(request):
    sessions = ParkingSession.objects.filter(
        status='active'
    ).select_related('vehicle').order_by('-created_at')

    return render(request, 'parking/vehicle_list.html', {'sessions': sessions})