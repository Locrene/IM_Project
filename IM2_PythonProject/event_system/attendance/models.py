from django.db import models


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Late', 'Late'),
    ]

    attendanceDate = models.DateField(null=True, blank=True)
    checkInTime = models.TimeField(null=True, blank=True)
    checkOutTime = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)

    event = models.ForeignKey('events.Event', on_delete=models.CASCADE)
    participant = models.ForeignKey('users.Participant', on_delete=models.CASCADE)

    def __str__(self):
        return str(self.id)