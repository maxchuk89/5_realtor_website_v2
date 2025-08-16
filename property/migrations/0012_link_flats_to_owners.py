from django.db import migrations


def link_flats_to_owners(apps, schema_editor):
    Flat = apps.get_model('property', 'Flat')
    Owner = apps.get_model('property', 'Owner')

    for flat in Flat.objects.all().iterator():
        name = (flat.owner or '').strip()
        if not name:
            continue

        phone_raw = (flat.owners_phonenumber or '').strip()
        phone_pure = (flat.owner_pure_phone or '').strip()

        qs = Owner.objects.filter(name=name)
        if phone_pure:
            qs = qs.filter(owner_pure_phone=phone_pure)
        elif phone_raw:
            qs = qs.filter(owners_phonenumber=phone_raw)

        owner = qs.first()
        if owner is None:
            owner, _ = Owner.objects.get_or_create(
                name=name,
                owners_phonenumber=phone_raw,
                owner_pure_phone=phone_pure,
            )

        flat.owners.add(owner)


class Migration(migrations.Migration):

    dependencies = [
        ('property', '0011_move_owners_from_flat'),
    ]

    operations = [
        migrations.RunPython(link_flats_to_owners, migrations.RunPython.noop),
    ]
