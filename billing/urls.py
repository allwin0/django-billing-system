from django.contrib import admin
from django.urls import path, include
from .views import GenerateBillView, InvoicePage


urlpatterns = [
    path('generate-bill/', GenerateBillView.as_view()),
    # path('bill-list/', BillListView.as_view()),
]