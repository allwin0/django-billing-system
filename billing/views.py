from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Bill, Product, BillItem
from .serializers import generateBillSerializer 
from .services.bill_service import BillingService

# Template Views

class BillingPage(APIView):
    def get(self, request):
        products = Product.objects.all()
                
        context = {
            'products': products
        }
        return render(request, "billing/billing.html", context)
    

class InvoicePage(APIView):
    def get(self, request, bill_id):

        bill = Bill.objects.get(id=bill_id)
        items = BillItem.objects.filter(bill=bill)

        context = {
            'bill': bill,
            'items': items
        }
        return render(request, "billing/invoice.html", context)

class HistoryPage(APIView):
    def get(self, request):

        selected_customer = request.GET.get('customer_email')

        customers = Bill.objects.values_list('customer_email', flat=True).distinct()

        purchase_detail = Bill.objects.filter(customer_email=selected_customer)

        context = {
            'customers': customers,
            'purchase_detail': purchase_detail,
            'selected_customer': selected_customer
        }
        return render(request, "billing/history.html", context)


# API Views

class GenerateBillView(APIView):
    def post(self, request):
        serializer = generateBillSerializer(data=request.data)
        if serializer.is_valid():
            result = BillingService.generate_bill(serializer.validated_data)
            return Response(result, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        bill = Bill.objects.all()
        serializer = generateBillSerializer(bill, many=True)
        return Response(serializer.data)

