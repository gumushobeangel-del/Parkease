from django import forms
from .models import Vehicle, ParkingSession, SignOut, ParkingRate


class VehicleForm(forms.ModelForm):

    class Meta:
        model = Vehicle
        fields = ['driver_name', 'vehicle_type', 'number_plate', 'vehicle_model', 'color', 'phone_number', 'nin_number']
        widgets = {
            'driver_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. John Mukasa'
            }),
            'vehicle_type': forms.Select(attrs={
                'class': 'form-select',
                'id': 'vehicleType'
            }),
            'number_plate': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. UAA123'
            }),
            'vehicle_model': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Toyota Corolla'
            }),
            'color': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. White'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 0701234567'
            }),
            'nin_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. CM90012345XXXX',
                'id': 'ninField'
            }),
        }
    # ← Meta ends here

    def clean_driver_name(self):
        name = self.cleaned_data.get('driver_name')
        if not name[0].isupper():
            raise forms.ValidationError("Driver name must start with a capital letter.")
        if any(char.isdigit() for char in name):
            raise forms.ValidationError("Driver name must not contain numbers.")
        return name

    def clean_number_plate(self):
        plate = self.cleaned_data.get('number_plate').upper().strip()
        if not plate.startswith('U'):
            raise forms.ValidationError("Number plate must start with 'U'.")
        if not plate.isalnum():
            raise forms.ValidationError("Number plate must be alphanumeric only.")
        if len(plate) >= 6:
            raise forms.ValidationError("Number plate must be less than 6 characters.")
        return plate

    def clean_phone_number(self):
        phone = self.cleaned_data.get('phone_number').strip()
        if not phone.isdigit():
            raise forms.ValidationError("Phone number must contain digits only.")
        if not (phone.startswith('07') or phone.startswith('03')):
            raise forms.ValidationError("Enter a valid Ugandan phone number (07XX or 03XX).")
        if len(phone) != 10:
            raise forms.ValidationError("Phone number must be 10 digits.")
        return phone

    def clean_nin_number(self):
        vehicle_type = self.cleaned_data.get('vehicle_type')
        nin = self.cleaned_data.get('nin_number', '').strip()
        if vehicle_type == 'boda_boda':
            if not nin:
                raise forms.ValidationError("NIN is required for Boda-boda drivers.")
            if len(nin) < 14:
                raise forms.ValidationError("Enter a valid NIN number.")
        return nin