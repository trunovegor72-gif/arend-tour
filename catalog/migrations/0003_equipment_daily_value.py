import django.db.models.expressions
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0002_slug'),
    ]

    operations = [
        migrations.AddField(
            model_name='equipment',
            name='daily_value',
            field=models.GeneratedField(db_persist=True, expression=django.db.models.expressions.CombinedExpression(models.F('price_per_day'), '*', models.F('total_count')), output_field=models.DecimalField(decimal_places=2, max_digits=12), verbose_name='Сумма за сутки'),
        ),
    ]
