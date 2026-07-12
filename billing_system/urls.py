"""
URL configuration for billing_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from billing.views import BillingPage, InvoicePage, HistoryPage
 
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('products.urls')),  
    path('api/', include('billing.urls')),  
    path('billing/', BillingPage.as_view(), name='billing'),
    path('invoice/<int:bill_id>/', InvoicePage.as_view(), name='invoice'),
    path('history/', HistoryPage.as_view(), name='history'),
]
