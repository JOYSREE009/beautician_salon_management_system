from django.db import models
from django.conf import settings

class Customer(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    Name = models.CharField(max_length=100)
    Phone = models.CharField(max_length=15)
    Address = models.CharField(max_length=255)
    Gender = models.CharField(max_length=50)
    Age = models.IntegerField()

    def __str__(self):
        return self.Name