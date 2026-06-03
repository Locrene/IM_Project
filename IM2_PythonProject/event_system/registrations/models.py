from django.db import models
import uuid

class Registration(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    referenceNumber = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    registrationDate = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    participant = models.ForeignKey('users.Participant', on_delete=models.CASCADE)
    event = models.ForeignKey('events.Event', on_delete=models.CASCADE)

    def __str__(self):
        return str(self.referenceNumber)

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.event and self.registrationDate > self.event.eventDate:
            raise ValidationError("Registration date cannot be later than event date")

        if self.event and self.event.registration_set.count() >= self.event.capacity:
            raise ValidationError("Event is already full")

#Ticket
class Ticket(models.Model):
    ticket_id = models.AutoField(primary_key=True)

    registration = models.OneToOneField('registrations.Registration', on_delete=models.CASCADE)
    ticket_code = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    issued_date = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def __str__(self):
        return self.ticket_code