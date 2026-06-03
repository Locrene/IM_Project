from django.db import models
from django.core.exceptions import ValidationError
from venue.models import Venue   # ✅ THIS is what you need


class EventCategory(models.Model):
    categoryName = models.CharField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.categoryName


class Event(models.Model):
    eventName = models.CharField(max_length=200)
    eventDate = models.DateField()
    startTime = models.TimeField()
    endTime = models.TimeField()
    capacity = models.IntegerField()
    description = models.TextField()

    venue = models.ForeignKey(Venue, on_delete=models.CASCADE)  # ✅ LINK

    def clean(self):
        if self.startTime >= self.endTime:
            raise ValidationError("End time must be after start time")

    def __str__(self):
        return self.eventName