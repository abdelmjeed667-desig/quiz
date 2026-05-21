"""
serializers.py

This module defines serializers for the shop application.
It is designed for use with Django REST Framework to convert
Product model instances into JSON-friendly data and to validate
incoming API data for Product creation or updates.

If you want to use this serializer in the current project, install
`djangorestframework` and import `ProductSerializer` in your API views.
"""

from rest_framework import serializers

from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
