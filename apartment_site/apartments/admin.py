from django.contrib import admin
from .models import Apartment

@admin.register(Apartment)
class ApartmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'address', 'price', 'rooms', 'area', 'floor', 'is_available')
    list_filter = ('is_available', 'rooms', 'floor')
    search_fields = ('title', 'address')
