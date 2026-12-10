from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    USER_TYPES = (
        ('owner', 'صاحب معدات'),
        ('client', 'زبون'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    wilaya = models.CharField(max_length=50, verbose_name="الولاية", default="عنابة")
    user_type = models.CharField(max_length=10, choices=USER_TYPES, default='client')

    def __str__(self):
        return f"{self.user.username} - {self.get_user_type_display()}"
