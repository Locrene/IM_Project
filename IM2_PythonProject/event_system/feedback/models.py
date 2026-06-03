from django.db import models

class FEEDBACK(models.Model):
    RATING_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
    ]

    feedbackID = models.AutoField(primary_key=True)
    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
    feedbackDate = models.DateField(auto_now_add=True)

    participant = models.ForeignKey('users.Participant', on_delete=models.CASCADE)
    event = models.ForeignKey('events.Event', on_delete=models.CASCADE)

    def __str__(self):
        return f"Feedback: {self.feedbackID}"
