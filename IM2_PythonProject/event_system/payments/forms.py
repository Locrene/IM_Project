from django import forms
from django.core.exceptions import ValidationError
from .models import Payment

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['registration', 'receipt_number', 'amount', 'payment_status']

        widgets = {
            'registration': forms.Select(attrs={'class': 'form-control'}),
            'receipt_number': forms.TextInput(attrs={'class': 'form-control'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control'}),
            'payment_status': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_registration(self):
        registration = self.cleaned_data.get('registration')

        if Payment.objects.filter(registration=registration).exists():
            raise ValidationError("This registration already has a payment.")

        return registration