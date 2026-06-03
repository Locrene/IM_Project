from django.db import models

# Create your models here.
class Equipment(models.Model):
    CONDITION_CHOICES = [
        ('Good', 'Good'),
        ('Damaged', 'Damaged'),
        ('Under Maintenance', 'Under Maintenance'),
    ]

    equipmentID = models.AutoField(primary_key=True)
    equipmentName = models.CharField(max_length=100)
    quantity = models.IntegerField()
    conditionStatus = models.CharField(max_length=50, choices=CONDITION_CHOICES)
    dateAcquired = models.DateField()

    def __str__(self):
        return self.equipmentName