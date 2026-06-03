from django.db import models


class Venue(models.Model):
    venueID = models.AutoField(primary_key=True)
    venueName = models.CharField(max_length=100)
    capacity = models.IntegerField()
    availabilityStatus = models.BooleanField(default=True)

    def __str__(self):
        return self.venueName