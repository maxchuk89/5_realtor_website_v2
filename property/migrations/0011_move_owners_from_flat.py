from django.db import migrations


def move_owners(apps, schema_editor):
    Flat = apps.get_model('property', 'Flat')
    Owner = apps.get_model('property', 'Owner')

    qs = Flat.objects.exclude(owner__isnull=True).exclude(owner__exact='')
    for flat in qs.iterator():
        name = (flat.owner or '').strip()
        phone = (flat.owners_phonenumber or '').strip()
        pure = (flat.owner_pure_phone or '').strip()
        Owner.objects.get_or_create(
            name=name,
            owners_phonenumber=phone,
            owner_pure_phone=pure,
        )


class Migration(migrations.Migration):

    dependencies = [
        ('property', '0010_owner'),
    ]

    operations = [
        migrations.RunPython(move_owners, migrations.RunPython.noop),
    ]
