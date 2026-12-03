from django.contrib import admin
from .models import Application, Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "deal_type", "property_type", "district", "price", "status")
    list_filter = ("deal_type", "property_type", "status")
    search_fields = ("title", "district", "address")


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("code", "client_name", "client_phone", "deal_type", "max_budget", "status")
    list_filter = ("deal_type", "status")
    search_fields = ("code", "client_name", "client_phone")