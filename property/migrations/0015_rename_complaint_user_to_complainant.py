from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings


class Migration(migrations.Migration):

    dependencies = [
        ('property', '0014_alter_flat_new_building'),
    ]

    operations = [
        migrations.RenameField(
            model_name='complaint',
            old_name='user',
            new_name='complainant',
        ),
        migrations.AlterField(
            model_name='complaint',
            name='complainant',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='filed_complaints',
                to=settings.AUTH_USER_MODEL,
                verbose_name='Кто жаловался'
            ),
        ),
    ]
