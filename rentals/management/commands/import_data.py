from contextlib import closing

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from catalog.models import Equipment
from db.database import connect
from rentals.models import Rental
from users.models import User


class Command(BaseCommand):
    help = "Перенос исходных записей из базы ПР7 в пустую базу сайта"

    @transaction.atomic
    def handle(self, *args, **options):
        if Equipment.objects.exists() or Rental.objects.exists():
            self.stdout.write("Каталог уже заполнен.")
            return
        with closing(connect()) as db:
            clients = {}
            for row in db.execute("SELECT * FROM clients"):
                clients[row["id"]] = User.objects.create_user(
                    username=f'client{row["id"]}', display_name=row["name"],
                    email=row["email"], phone=row["phone"],
                )
            for row in db.execute("SELECT * FROM equipment"):
                slug = slugify(row["name"], allow_unicode=True)
                Equipment.objects.create(slug=slug, **dict(row))
            for row in db.execute("SELECT * FROM rentals"):
                data = dict(row)
                owner = clients[data.pop("client_id")]
                closed = data.pop("is_closed")
                status = Rental.Status.COMPLETED if closed else Rental.Status.ACTIVE
                Rental.objects.create(owner=owner, status=status, **data)
        self.stdout.write("Данные перенесены.")
