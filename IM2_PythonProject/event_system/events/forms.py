from django import forms
from .models import Event

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = [
            'eventName',
            'venue',
            'eventDate',
            'startTime',
            'endTime',
            'capacity',
            'description'
        ]