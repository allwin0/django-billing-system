from django.contrib import admin
from .models import Bill, BillItem

# Register your models here.

@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ('customer_email', 'paid_amount', 'subtotal', 'tax_amount', 'grand_total', 'balance_amount')
    list_filter = ('customer_email', 'paid_amount', 'subtotal', 'tax_amount', 'grand_total', 'balance_amount')
    search_fields = ('customer_email', 'paid_amount', 'subtotal', 'tax_amount', 'grand_total', 'balance_amount')
    ordering = ('customer_email', 'paid_amount', 'subtotal', 'tax_amount', 'grand_total', 'balance_amount')
    

@admin.register(BillItem)
class BillItemAdmin(admin.ModelAdmin):
    list_display = ('bill', 'product', 'quantity', 'unit_price', 'tax_percentage', 'tax_amount', 'total_amount')
   
    
