from django.db import models


class Product(models.Model):
    ProductName = models.CharField(max_length=100)
    Price = models.DecimalField(max_digits=8, decimal_places=2)
    ExpiryDate = models.DateField(null=True, blank=True)
    Category = models.CharField(max_length=100)

    def __str__(self):
        return self.ProductName
