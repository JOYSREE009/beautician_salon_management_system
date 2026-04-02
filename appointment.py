from django.db import models
from django.conf import settings
from .customer import Customer


class Appointment(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    )
    customer = models.ForeignKey(
            Customer,
            on_delete=models.CASCADE,
            related_name="appointments"
        )
    
    service = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer} - {self.service}"

    @property
    def payment_exists(self):
        return hasattr(self, 'payment')