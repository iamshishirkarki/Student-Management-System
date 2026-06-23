from django.db import models

class Holiday(models.Model):
    HOLIDAY_TYPES = [
        ('Public Holiday', 'Public Holiday'),
        ('School Holiday', 'School Holiday'),
        ('Exam Holiday', 'Exam Holiday'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=200)
    holiday_type = models.CharField(max_length=50, choices=HOLIDAY_TYPES, default='Public Holiday')
    start_date = models.DateField()
    end_date = models.DateField()
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.start_date} to {self.end_date})"
