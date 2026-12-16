from django.core.validators import MinValueValidator
from django.db import models


class Equipment(models.Model):
    name = models.CharField("Название", max_length=100)
    category = models.CharField("Категория", max_length=60)
    price_per_day = models.DecimalField("Цена за сутки", max_digits=8, decimal_places=2,
                                        validators=[MinValueValidator(1)])
    total_count = models.PositiveIntegerField("Количество", validators=[MinValueValidator(1)])

    class Meta:
        ordering = ["name"]
        verbose_name = "снаряжение"
        verbose_name_plural = "Снаряжение"

    def __str__(self):
        return self.name
