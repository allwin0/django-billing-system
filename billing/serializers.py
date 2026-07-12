from rest_framework import serializers
from .models import Bill


class BillItemSerializer(serializers.Serializer):

    product_id = serializers.CharField()

    quantity = serializers.IntegerField(min_value=1)


class generateBillSerializer(serializers.Serializer):

    customer_email = serializers.EmailField()

    paid_amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    products = BillItemSerializer(many=True)

    denominations = serializers.DictField()