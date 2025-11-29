from django.db import models


class Task(models.Model):
    task=models.CharField(max_length=250)
    is_completed=models.BooleanField(default=False)
    create_at=models.DateField(auto_now_add=True)
    update_at=models.DateField(auto_now=True)
    
    def __str__(self):
        return self.task