from django.contrib import admin
from .models import Delivery

class DeliveryAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'customer_name', 'address', 'phone', 'status']
    list_display_links = ['order_number', 'customer_name']

admin.site.register(Delivery, DeliveryAdmin)