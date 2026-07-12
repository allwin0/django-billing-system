from django.db import models

# Create your models here.
class Product(models.Model):
    product_id = models.CharField(max_length=100, primary_key=True)
    name = models.CharField(max_length=100)
    available_stock = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    tax_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} -- {self.product_id}"
