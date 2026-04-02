from django.db import models
from django.conf import settings

class Beautician(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    contact_number = models.CharField(max_length=15)
    address = models.CharField(max_length=255)
    experience = models.IntegerField()
    specialization = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
     return self.user.email if self.user else "No User"