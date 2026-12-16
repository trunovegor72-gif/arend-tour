from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand, CommandError

from users.models import User


class Command(BaseCommand):
    help = "Добавить сотрудника в группу проката"

    def add_arguments(self, parser):
        parser.add_argument("username")

    def handle(self, username, **options):
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise CommandError("Пользователь не найден.")
        group, _ = Group.objects.get_or_create(name="Сотрудники проката")
        group.permissions.add(*Permission.objects.filter(
            content_type__app_label="catalog", codename__in=["view_equipment", "upload_photo"],
        ))
        user.groups.add(group)
        self.stdout.write(f"{username} — {group.name}")
