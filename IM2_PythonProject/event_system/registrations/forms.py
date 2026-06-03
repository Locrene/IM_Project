from django import forms
from .models import Registration

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['registrationDate', 'status', 'participant', 'event']
        widgets = {
            'registrationDate': forms.DateInput(
                attrs={
                    'class': 'form-control datepicker',
                    'placeholder': 'Select date'
                }
            )
        }