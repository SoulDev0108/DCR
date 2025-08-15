from django.contrib import admin

from .models import Country, Region


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name', 'alpha2Code', 'alpha3Code', 'population', 'capital', 'region')
    list_filter = ('region',)
    search_fields = ('name', 'capital', 'alpha2Code', 'alpha3Code')


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
