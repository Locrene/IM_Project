from django.db import models

class CERTIFICATE(models.Model):
    STATUS_CHOICES = [
        ('Issued', 'Issued'),
        ('Revoked', 'Revoked'),
    ]

    certificateCode = models.CharField(max_length=100, unique=True)
    issueDate = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Issued')

    event = models.ForeignKey('events.Event', on_delete=models.CASCADE)
    participant = models.ForeignKey('users.Participant', on_delete=models.CASCADE)

    def __str__(self):
        return self.certificateCode