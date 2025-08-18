from django.contrib import admin
from .models import Flat, Complaint, Owner


class OwnerFlatInline(admin.TabularInline):
    model = Owner.flats.through
    raw_id_fields = ['owner']
    extra = 0
    verbose_name = 'Собственник'
    verbose_name_plural = 'Собственники'


class FlatAdmin(admin.ModelAdmin):
    search_fields = ['town', 'address']
    readonly_fields = ['created_at']
    fields = [
        'description', 'price', 'town',
        'town_district', 'address', 'floor',
        'rooms_number', 'living_area',
        'has_balcony', 'active', 'construction_year',
        'new_building', 'likes',
        'created_at'
    ]
    list_display = ['address', 'price', 'new_building', 'construction_year', 'town']
    list_editable = ['new_building']
    list_display_links = ['address']
    list_filter = ['new_building', 'has_balcony', 'active', 'rooms_number', 'construction_year', 'town']
    raw_id_fields = ['likes']
    inlines = [OwnerFlatInline]


class ComplaintAdmin(admin.ModelAdmin):
    raw_id_fields = ['flat', 'complainant']


class OwnerAdmin(admin.ModelAdmin):
    search_fields = ['name', 'owner_pure_phone', 'owners_phonenumber']
    list_display = ['name', 'owner_pure_phone']
    raw_id_fields = ['flats']


admin.site.register(Flat, FlatAdmin)
admin.site.register(Complaint, ComplaintAdmin)
admin.site.register(Owner, OwnerAdmin)
