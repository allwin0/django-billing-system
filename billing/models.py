from django.db import models
from products.models import Product
from django.db.models import AutoField
# Create your models here.

class Bill(models.Model):
    id = AutoField(primary_key=True)
    customer_email = models.EmailField(unique=False)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2)
    grand_total = models.DecimalField(max_digits=10, decimal_places=2)
    balance_amount = models.DecimalField(max_digits=10, decimal_places=2)

    balance_denominations = models.JSONField(default=dict)
    
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"Bill - {self.customer_email} - {self.created_at}"


class BillItem(models.Model):
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    tax_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Bill - {self.product.name}"
