from django.db import models
from django.contrib.auth.models import User
from equipment.models import Equipment

class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'قيد الانتظار'),
        ('confirmed', 'مؤكد'),
        ('rejected', 'مرفوض'),
        ('completed', 'مكتمل'),
    )
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, verbose_name="المعدة")
    client = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="الزبون")
    start_date = models.DateField(verbose_name="تاريخ البداية")
    end_date = models.DateField(verbose_name="تاريخ النهاية")
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="المبلغ الإجمالي")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name="الحالة")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"طلب {self.client.username} لـ {self.equipment.name} ({self.get_status_display()})"
