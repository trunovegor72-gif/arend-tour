from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Rental(models.Model):
    equipment = models.ForeignKey("catalog.Equipment", on_delete=models.PROTECT,
                                  related_name="rentals", verbose_name="Снаряжение")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
                              related_name="rentals", verbose_name="Клиент")
    quantity = models.PositiveIntegerField("Количество", default=1,
                                           validators=[MinValueValidator(1)])
    start_date = models.DateField("Дата выдачи")
    end_date = models.DateField("Дата возврата")
    is_closed = models.BooleanField("Завершена", default=False)

    class Meta:
        ordering = ["-start_date", "-pk"]
        verbose_name = "аренда"
        verbose_name_plural = "Аренды"
        constraints = [
            models.CheckConstraint(condition=models.Q(end_date__gt=models.F("start_date")),
                                   name="valid_rental_dates"),
        ]

    def cost(self):
        days = (self.end_date - self.start_date).days
        total = self.equipment.price_per_day * self.quantity * days
        if days >= 7:
            total *= Decimal("0.90")
        return round(total, 2)

    def __str__(self):
        return f"№ {self.pk} · {self.equipment}"
