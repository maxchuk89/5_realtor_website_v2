from django.db import migrations
import phonenumbers
from phonenumbers.phonenumberutil import NumberParseException, PhoneNumberFormat


def normalize_owner_phones(apps, schema_editor):
    Flat = apps.get_model('property', 'Flat')
    for flat in Flat.objects.all().iterator():
        raw = (flat.owners_phonenumber or '').strip()
        normalized = ''  # пустая строка вместо None, т.к. поле NOT NULL
        if raw:
            try:
                parsed = phonenumbers.parse(raw, 'RU')
                if phonenumbers.is_valid_number(parsed):
                    normalized = phonenumbers.format_number(parsed, PhoneNumberFormat.E164)
            except NumberParseException:
                pass
        flat.owner_pure_phone = normalized
        flat.save(update_fields=['owner_pure_phone'])


class Migration(migrations.Migration):

    dependencies = [
        ('property', '0008_flat_owner_pure_phone'),
    ]

    operations = [
        migrations.RunPython(normalize_owner_phones, migrations.RunPython.noop),
    ]
