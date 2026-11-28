from django.contrib import admin
from .models import Reply,Category,Ticket

class AdminModel(admin.ModelAdmin):
    list_display = [
        'title',
        'owner',
        'category',
        'priority',
        'status',
        'created_at'
    ]

    list_filter = ['status', 'priority', 'category']

    search_fields = ['title', 'description']

admin.site.register(Ticket,AdminModel)    
admin.site.register(Category)    
admin.site.register(Reply)    

# Register your models here.
