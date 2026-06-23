from django.db import models
from Subject.models import Subject

class DailyRoutine(models.Model):
    DAYS_OF_WEEK = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ]

    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='routines')
    day = models.CharField(max_length=20, choices=DAYS_OF_WEEK)
    start_time = models.TimeField()
    end_time = models.TimeField()
    room_number = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.subject.name} - {self.day} ({self.start_time} - {self.end_time})"
