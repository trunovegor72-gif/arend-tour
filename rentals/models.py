from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse


class RentalQuerySet(models.QuerySet):
    def active(self):
        return self.filter(status=Rental.Status.ACTIVE)

    def overlapping(self, start, end):
        return self.active().filter(start_date__lt=end, end_date__gt=start)

    def with_details(self):
        return self.select_related("equipment", "owner")


class Rental(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", "Активна"
        CANCELLED = "cancelled", "Отменена"
        COMPLETED = "completed", "Завершена"

    objects = RentalQuerySet.as_manager()

    equipment = models.ForeignKey("catalog.Equipment", on_delete=models.PROTECT,
                                  related_name="rentals", verbose_name="Снаряжение")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
                              related_name="rentals", verbose_name="Клиент")
    quantity = models.PositiveIntegerField("Количество", default=1,
                                           validators=[MinValueValidator(1)])
    start_date = models.DateField("Дата выдачи")
    end_date = models.DateField("Дата возврата")
    status = models.CharField("Статус", max_length=12, choices=Status.choices,
                              default=Status.ACTIVE)

    class Meta:
        ordering = ["-start_date", "-pk"]
        verbose_name = "аренда"
        verbose_name_plural = "Аренды"
        constraints = [
            models.CheckConstraint(condition=models.Q(end_date__gt=models.F("start_date")),
                                   name="valid_rental_dates"),
        ]

    def get_absolute_url(self):
        return reverse("rentals:detail", args=[self.pk])

    def cost(self):
        days = (self.end_date - self.start_date).days
        total = self.equipment.price_per_day * self.quantity * days
        if days >= 7:
            total *= Decimal("0.90")
        return round(total, 2)

    def __str__(self):
        return f"№ {self.pk} · {self.equipment}"
