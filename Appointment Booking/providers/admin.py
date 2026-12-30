from django.contrib import admin
from .models import Provider


@admin.register(Provider)
class ProviderAdmin(admin.ModelAdmin):

    list_display = (
        "provider",
        "specialization",
        "experience_years",
        "is_active",
    )

    list_filter = (
        "is_active",
        "specialization",
    )

    search_fields = (
        "provider__email",
        "specialization",
    )