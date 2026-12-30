from django.db import models
from django.conf import settings


class Provider(models.Model):

    provider = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="provider_profile"
    )

    specialization = models.CharField(
        max_length=150,
        verbose_name="تخصص"
    )

    bio = models.TextField(
        max_length=500,
        blank=True,
        verbose_name="درباره ارائه‌دهنده"
    )

    experience_years = models.PositiveIntegerField(
        default=0,
        verbose_name="سابقه کاری (سال)"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.provider.get_full_name()} - {self.specialization}"