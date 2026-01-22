from rest_framework import serializers
from .models import Address
class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ['id', 'name', 'street', 'city']
# serializers.py is created for Product model with fields id, name, price, quantity, and description.
