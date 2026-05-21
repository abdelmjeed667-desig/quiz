# pyrefly: ignore [missing-import]
from django.db import models

class Delivery(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'قيد الانتظار'),
        ('Delivered', 'تم التوصيل'),
        ('Cancelled', 'ملغي'),
    ]

    customer_name = models.CharField(max_length=100, verbose_name="اسم العميل")
    order_number = models.IntegerField(verbose_name="رقم الطلب")
    address = models.CharField(max_length=200, verbose_name="عنوان التوصيل")
    phone = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending', verbose_name="حالة الطلب")

    def __str__(self):
        return f"طلب #{self.order_number} - {self.customer_name}"
