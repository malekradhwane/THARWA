from django.contrib import admin
from .models import Equipment

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price_per_day', 'location', 'is_available', 'owner')
    list_filter = ('category', 'is_available')
    search_fields = ('name', 'location')
