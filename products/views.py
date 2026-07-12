from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import generics, status
from rest_framework.views import APIView
from .models import Product
from .serializers import ProductSerializer

# Create your views here.


class ProductView(APIView):
    productData = Product.objects.all()

    def get(self, request):
        serializers = ProductSerializer(self.productData, many=True)
        return Response(serializers.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializers = ProductSerializer(data=request.data)
        try:
            if serializers.is_valid():
                serializers.save()
                return Response(self.productData)
            return Response(serializers.errors)
        except Exception as e:
            return Response(str(e), status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    
    
    # def post(self, request):
    #     serializers = ProductSerializer(data=request.data)
    #     if serializers.is_valid():
    #         serializers.save()
    #         return Response(self.productData)
    #     return Response(serializers.errors)