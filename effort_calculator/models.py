from django.db import models
from django.db.models import F
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils import timezone
from datetime import date, timedelta, datetime, time

class AnnotationManager(models.QuerySet):
    def testme(self):
        return self.annotate(fake_attribute=F('importance')+F('effort'))
    
class Tasks(models.Model):
    objects = AnnotationManager.as_manager()    # links manager

    CHOICES = [
        (1, 'Low'),
        (2, 'Medium-Low'),
        (3, 'Medium'),
        (4, 'Medium-High'),
        (5, 'High'),
    ]
    id = models.AutoField(primary_key=True)     # allows for identical names 
    name = models.CharField(max_length = 100)
    effort = models.PositiveSmallIntegerField(
        validators=[MaxValueValidator(10), MinValueValidator(1)]  # minimum is necessary for computations
    )
    due_date = models.DateField(default=date.today)
    due_time = models.TimeField(default=time(23, 59), blank=True)   # currently doesn't allow for endless or open-ended tasks, maybe good?
    importance = models.PositiveSmallIntegerField(choices=CHOICES, default=1)
    estimated_duration = models.DurationField(default=timedelta(hours=1))
    completed = models.BooleanField(default=False)
    active = models.BooleanField(default=False)

    @property
    def pretty_duration(self):    # time deltas don't display cleanly
        if not self.estimated_duration:
            return "0:00"   # 0 case
        
        total_seconds = int(self.estimated_duration.total_seconds())
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        
        return f"{hours}:{minutes:02d}"
    
    @property
    def timedelta_left(self):
        due = datetime.combine(self.due_date, self.due_time)   # finds due time
        return timezone.make_aware(due) - timezone.now()
    
    @property
    def time_left(self):
  
        if self.timedelta_left <= timedelta(0):
            return "Overdue"
        else:

            total_seconds = int(self.timedelta_left.total_seconds())
            
            days = total_seconds // 86400
            hours = (total_seconds % 86400) // 3600
            minutes = (total_seconds % 3600) // 60
            
            return f"{days}d {hours:02}:{minutes:02}"

    @property
    def urgency(self):
        if self.timedelta_left < timedelta(0):    # timedelta is negative when "overdue"
            return 6 # max urgency + 1, might want overdue flag?
        else:
            deadline_pressure = 1/(self.timedelta_left.days+1) # avoids div/0
        return self.importance * deadline_pressure
    
    def __str__(self):
        return f'Task:{self.name}, Effort:{self.effort} Due:{self.due_date} at {self.due_time}'

