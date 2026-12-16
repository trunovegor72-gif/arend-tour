from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    display_name = models.CharField("Имя", max_length=120, blank=True)
    phone = models.CharField("Телефон", max_length=25, blank=True)

    def __str__(self):
        return self.display_name or self.username
