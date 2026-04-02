import uuid
from django.db import models
from django.core.exceptions import ValidationError
from salon.models.appointment import Appointment


class Payment(models.Model):
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE,
        related_name="payment"
    )

    receipt_number = models.CharField(
        max_length=20,
        unique=True,
        editable=False,
        null=True,
        blank=True
    )

    amount = models.DecimalField(max_digits=8, decimal_places=2)

    payment_date = models.DateTimeField(auto_now_add=True)

    PAYMENT_METHODS = [
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('upi', 'UPI'),
        ('other', 'Other'),
    ]

    payment_method = models.CharField(
        max_length=50,
        choices=PAYMENT_METHODS,
        default='cash'
    )

    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default='pending'
    )

    def save(self, *args, **kwargs):

        if self.appointment.status == "Cancelled":
            raise ValidationError("Cannot pay for cancelled appointment.")

        if not self.receipt_number:
            self.receipt_number = "RCPT-" + uuid.uuid4().hex[:8].upper()

        super().save(*args, **kwargs)

        if self.payment_status == "completed":
            if self.appointment.status != "Completed":
                self.appointment.status = "Completed"
                self.appointment.save(update_fields=["status"])

    def __str__(self):
        return f"{self.receipt_number} - ₹{self.amount}"