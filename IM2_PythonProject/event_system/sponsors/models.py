from django.db import models

# Create your models here.
class Sponsor(models.Model):
    SPONSOR_LEVEL = [
        ('TITLE', 'Title Sponsor'),
        ('PLATINUM', 'Platinum'),
        ('GOLD', 'Gold'),
        ('SILVER', 'Silver'),
        ('BRONZE', 'Bronze'),
    ]

    name = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    sponsor_level = models.CharField(
        max_length=10,
        choices=SPONSOR_LEVEL,
        default='BRONZE'
    )

    contribution_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    website = models.URLField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.event.name}"