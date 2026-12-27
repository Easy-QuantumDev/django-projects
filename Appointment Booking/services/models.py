from django.db import models
from django.core.validators import MinValueValidator
class Services(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(max_length=255)
    duration_time = models.PositiveIntegerField(validators=[MinValueValidator])
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.title


# Create your models here.
