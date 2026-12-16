from django.db import migrations, models
from django.utils.text import slugify


def fill_slugs(apps, schema_editor):
    for item in apps.get_model("catalog", "Equipment").objects.all():
        item.slug = slugify(item.name, allow_unicode=True) or str(item.pk)
        item.save(update_fields=["slug"])


class Migration(migrations.Migration):
    dependencies = [("catalog", "0001_initial")]
    operations = [
        migrations.AddField(
            model_name="equipment", name="slug",
            field=models.SlugField(max_length=120, null=True, allow_unicode=True),
        ),
        migrations.RunPython(fill_slugs, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="equipment", name="slug",
            field=models.SlugField("Адрес", allow_unicode=True, max_length=120, unique=True),
        ),
    ]
