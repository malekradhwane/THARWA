from django.db import models
from django.contrib.auth.models import User

class Equipment(models.Model):
    CATEGORY_CHOICES = (
        ('AGRI', 'فلاحي (AGRI)'),
        ('BTP', 'بناء وأشغال عمومية (BTP)'),
    )
    WILAYA_CHOICES = (
        ('Annaba', 'عنابة'),
        ('Guelma', 'قالمة'),
        ('El Tarf', 'الطارف'),
    )

    owner = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="المالك")
    name = models.CharField(max_length=100, verbose_name="اسم المعدة")
    category = models.CharField(max_length=4, choices=CATEGORY_CHOICES, verbose_name="القسم")
    description = models.TextField(verbose_name="الوصف", blank=True)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر اليومي (دج)")
    wilaya = models.CharField(max_length=20, choices=WILAYA_CHOICES, default='Annaba', verbose_name="الولاية")
    location = models.CharField(max_length=100, verbose_name="البلدية / العنوان")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, verbose_name="خط العرض")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, verbose_name="خط الطول")
    image = models.ImageField(upload_to='equipment_images/', blank=True, null=True, verbose_name="صورة المعدة")
    is_available = models.BooleanField(default=True, verbose_name="متاحة للكراء")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.get_wilaya_display()})"
