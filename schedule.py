from django.db import models
from .beautician import Beautician 

class Schedule(models.Model):
    beautician = models.ForeignKey(Beautician, on_delete=models.CASCADE)
    AvailableDate = models.DateField()
    StartTime = models.TimeField()
    EndTime = models.TimeField()
    ShiftTime = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.beautician.Name} - {self.AvailableDate}"
