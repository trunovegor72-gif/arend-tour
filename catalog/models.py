from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse


class Equipment(models.Model):
    name = models.CharField("Название", max_length=100)
    slug = models.SlugField("Адрес", allow_unicode=True, unique=True, max_length=120)
    image = models.ImageField("Фото", upload_to="equipment/", blank=True)
    category = models.CharField("Категория", max_length=60)
    price_per_day = models.DecimalField("Цена за сутки", max_digits=8, decimal_places=2,
                                        validators=[MinValueValidator(1)])
    total_count = models.PositiveIntegerField("Количество", validators=[MinValueValidator(1)])

    daily_value = models.GeneratedField(
        expression=models.F("price_per_day") * models.F("total_count"),
        output_field=models.DecimalField(max_digits=12, decimal_places=2),
        db_persist=True, verbose_name="Сумма за сутки",
    )

    def get_absolute_url(self):
        return reverse("catalog:detail", kwargs={"slug": self.slug})

    class Meta:
        ordering = ["name"]
        permissions = [("upload_photo", "Может менять фото снаряжения")]
        verbose_name = "снаряжение"
        verbose_name_plural = "Снаряжение"

    def __str__(self):
        return self.name
