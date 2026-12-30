from django.db import models
from django.core.validators import MinValueValidator
from providers.models import Provider


class Services(models.Model):

    provider = models.ForeignKey(
        Provider,
        on_delete=models.CASCADE,
        related_name="services",
        verbose_name="ارائه‌دهنده"
    )

    title = models.CharField(
        max_length=150,
        verbose_name="عنوان خدمت"
    )

    description = models.TextField(
        blank=True,
        verbose_name="توضیحات"
    )

    duration_time = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        verbose_name="مدت‌زمان (دقیقه)"
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title