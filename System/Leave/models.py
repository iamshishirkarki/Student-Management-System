from django.db import models



class LeaveApplication(models.Model):


    student_name = models.CharField(max_length=200)
    reason = models.TextField()
    from_date = models.DateField()
    to_date = models.DateField()

    applied_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.from_date} to {self.to_date}"
