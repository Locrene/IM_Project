from django.db import models

# Create your models here.
class Announcement(models.Model):
    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ]

    announcementID = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    content = models.TextField()
    priorityLevel = models.CharField(max_length=50, choices=PRIORITY_CHOICES)
    datePosted = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title