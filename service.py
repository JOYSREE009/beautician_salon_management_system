from django.db import models

class Service(models.Model):

    CATEGORY_CHOICES = [
        ("Hair Cut", "Hair Cut"),
        ("Facial", "Facial"),
        ("Hair Care", "Hair Care"),
        ("Nail Care", "Nail Care"),
        ("Waxing", "Waxing"),
    ]

    ServiceName = models.CharField(max_length=100)

    Price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    Category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    Image = models.ImageField(
        upload_to="services/",
        null=True,
        blank=True
    )

    def __str__(self):
        return self.ServiceName