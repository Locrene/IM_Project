from django import forms
from registrations.models import Registration

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['registrationDate', 'status', 'participant', 'event']