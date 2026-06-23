from django.db import models
from Subject.models import Subject


class Exam(models.Model):
    EXAM_TYPE_CHOICES = [
        ('Unit Test', 'Unit Test'),
        ('Mid Term', 'Mid Term'),
        ('Final', 'Final'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=200)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='exams')
    exam_type = models.CharField(max_length=50, choices=EXAM_TYPE_CHOICES, default='Final')
    exam_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    total_marks = models.PositiveIntegerField()
    passing_marks = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} - {self.subject.name} ({self.exam_date})"
