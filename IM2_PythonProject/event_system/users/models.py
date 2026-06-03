from django.db import models

#USER (Parent Class)
class User(models.Model):
    ACCOUNT_STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]

    userID = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    contactNumber = models.CharField(max_length=100)
    accountStatus = models.CharField(max_length=50, choices=ACCOUNT_STATUS_CHOICES, default='Active')

    def __str__(self):
        return self.username

#Child Class

#STAFF
class Staff(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"Staff: {self.user.username}"

#ORGANIZER
class Organizer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=100)

    def __str__(self):
        return f"Organizer: {self.user.username}"

#PARTICIPANT
class Participant(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    studentID = models.CharField(max_length=50, unique=True)
    yearLevel = models.IntegerField()
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.user.name

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.yearLevel < 1 or self.yearLevel > 5:
            raise ValidationError("Year level must be between 1 and 5")
        if not self.course:
            raise ValidationError("Course must not be empty")