from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'stock']
    list_display_links = ['name']

admin.site.register(Product, ProductAdmin)