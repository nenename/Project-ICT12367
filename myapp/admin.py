from django.contrib import admin
from .models import Medicine

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display  = ['med_code', 'name', 'category', 'unit', 'stock', 'price', 'expire_date', 'status']
    list_filter   = ['category', 'status', 'unit']
    search_fields = ['med_code', 'name', 'supplier']
    ordering      = ['med_code']
