from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class ClientAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Прокат", {"fields": ("display_name", "phone")}),)
    list_display = ("username", "display_name", "email", "is_staff")
    search_fields = ("username", "display_name", "email")
