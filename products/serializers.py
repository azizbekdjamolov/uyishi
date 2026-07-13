from rest_framework import serializers
from products.models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'incoming_price', 'stock', 'created_data']
        read_only_fields = ['id', 'created_data']