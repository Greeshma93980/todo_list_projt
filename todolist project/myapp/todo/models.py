from django.db import models

# Create your models here.
from django.contrib.auth.models import User
class Task(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    task_name=models.CharField(max_length=255)
    task_date=models.DateField()
    task_time=models.TimeField()
    status_choices=[("pending","pending"),("completed","completed")]
    status=models.CharField(max_length=10,choices=status_choices,)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.task_name}({self.status})"