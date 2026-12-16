from django.contrib import admin

from rentals.models import Rental

from .models import Equipment


class RentalInline(admin.TabularInline):
    model = Rental
    extra = 0


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price_per_day", "total_count", "daily_value")
    prepopulated_fields = {"slug": ("name",)}
    list_filter = ("category",)
    search_fields = ("name",)
    ordering = ("name",)
    inlines = [RentalInline]
