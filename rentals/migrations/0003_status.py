from django.db import migrations, models


def to_status(apps, schema_editor):
    Rental = apps.get_model("rentals", "Rental")
    Rental.objects.filter(is_closed=True).update(status="completed")


def to_closed(apps, schema_editor):
    Rental = apps.get_model("rentals", "Rental")
    Rental.objects.exclude(status="active").update(is_closed=True)


class Migration(migrations.Migration):
    dependencies = [("rentals", "0002_initial")]
    operations = [
        migrations.AddField(
            model_name="rental", name="status",
            field=models.CharField("Статус", max_length=12, default="active", choices=[
                ("active", "Активна"), ("cancelled", "Отменена"), ("completed", "Завершена"),
            ]),
        ),
        migrations.RunPython(to_status, to_closed),
        migrations.RemoveField(model_name="rental", name="is_closed"),
    ]
