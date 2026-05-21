"""
serializers.py

This module defines serializers for the delivery application.
It is designed for use with Django REST Framework to convert
Delivery model instances into JSON-friendly data and to validate
incoming API data for Delivery creation or updates.

If you want to use this serializer in the current project, install
`djangorestframework` and import `DeliverySerializer` in your API views.
"""

from rest_framework import serializers

from .models import Delivery


class DeliverySerializer(serializers.ModelSerializer):
    class Meta:
        model = Delivery
        fields = '__all__'