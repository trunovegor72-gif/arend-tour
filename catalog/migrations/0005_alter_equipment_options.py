from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0004_equipment_image'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='equipment',
            options={'ordering': ['name'], 'permissions': [('upload_photo', 'Может менять фото снаряжения')], 'verbose_name': 'снаряжение', 'verbose_name_plural': 'Снаряжение'},
        ),
    ]
