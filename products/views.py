from django.shortcuts import render
from products.models import Product
from products.serializers import ProductSerializer
from rest_framework.generics import  ListCreateAPIView

# Create your views here.

class ProductListCreateView(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer