from django.contrib import admin
from .models import (
    UserInfo,
    TourPackage,
    Vehicle,
    Service,
    Enquiry,
)

# Register your models here.


@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'duration', 'starting_price', 'is_active', 'display_order')
    list_filter = ('is_active',)
    search_fields = ('name', 'location')
    list_editable = ('is_active', 'display_order')


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('vehicle_name',  'vehicle_type', 'seat_capacity', 'is_available', 'is_active', 'display_order')
    list_filter = ('vehicle_type', 'is_available', 'is_active', 'fuel_type', 'transmission')
    search_fields = ('vehicle_name',)
    list_editable = ('is_available', 'is_active', 'display_order')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon_class', 'is_active', 'display_order')
    list_editable = ('is_active', 'display_order')

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'mobile_no', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'mobile_no')
    readonly_fields = ('created_at',)


admin.site.register(UserInfo)
