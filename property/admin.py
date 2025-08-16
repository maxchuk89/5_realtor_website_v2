from django.contrib import admin
from .models import Flat, Complaint, Owner


class FlatAdmin(admin.ModelAdmin):
    search_fields = ['town', 'address', 'owner']
    readonly_fields = ['created_at']

    fields = [
        'owner', 'owners_phonenumber', 'owner_pure_phone',
        'description', 'price', 'town',
        'town_district', 'address', 'floor',
        'rooms_number', 'living_area',
        'has_balcony', 'active', 'construction_year',
        'new_building', 'likes',
        'created_at'
    ]

    list_display = ['address', 'price', 'new_building', 'construction_year', 'town',
                    'owners_phonenumber', 'owner_pure_phone']
    list_editable = ['new_building']
    list_display_links = ['address']

    list_filter = ['new_building', 'has_balcony', 'active', 'rooms_number', 'construction_year', 'town']
    raw_id_fields = ['likes']


class ComplaintAdmin(admin.ModelAdmin):
    raw_id_fields = ['flat', 'user']


class OwnerAdmin(admin.ModelAdmin):
    search_fields = ['name', 'owner_pure_phone', 'owners_phonenumber']
    list_display = ['name', 'owner_pure_phone']
    raw_id_fields = ['flats']


admin.site.register(Flat, FlatAdmin)
admin.site.register(Complaint, ComplaintAdmin)
admin.site.register(Owner, OwnerAdmin)
