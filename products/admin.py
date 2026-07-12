from django.contrib import admin
from .models import Product

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_id', 'name', 'available_stock', 'price', 'tax_percentage')
    list_filter = ('product_id', 'name', 'available_stock', 'price', 'tax_percentage')
    search_fields = ('product_id', 'name')
    ordering = ('product_id', 'name', 'available_stock', 'price', 'tax_percentage')
    