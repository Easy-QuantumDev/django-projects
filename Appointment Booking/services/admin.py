from django.contrib import admin
from .models import Services

@admin.register(Services)

class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title','duration_time','is_active']
    search_fields = ['title']
    list_filter = ['is_active']
    

# Register your models here.
