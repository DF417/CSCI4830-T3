from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from datetime import date

class Tasks(models.Model):
    id = models.AutoField(primary_key=True)     # allows for identical names 
    name = models.CharField(max_length = 100)
    effort = models.PositiveSmallIntegerField(  # constrains effort from 0-10
        validators=[
            MaxValueValidator(10)               # minimum is implied
        ]
    )
    due_date = models.DateField(default=date.today)
    due_time = models.TimeField(null=True)
    
    def __str__(self):
        return f'Task:{self.name}, Effort:{self.effort} Due:{self.due_date}{self.due_time}'

