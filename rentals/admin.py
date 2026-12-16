from django.contrib import admin

from .models import Rental


@admin.register(Rental)
class RentalAdmin(admin.ModelAdmin):
    list_display = ("id", "equipment", "owner", "quantity", "start_date", "end_date", "status")
    list_filter = ("status", "start_date")
    search_fields = ("equipment__name", "owner__display_name", "owner__username")
    list_select_related = ("equipment", "owner")
    ordering = ("-start_date",)
    list_per_page = 15
