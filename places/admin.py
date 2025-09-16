from django.contrib import admin
from .models import Place


class PlaceAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'rating', 'user', 'created_at']

    list_filter = ['type', 'rating', 'created_at']

    search_fields = ['name', 'description', 'location']

    fieldsets = [
        ('Основна інформація', {
            'fields': ['name', 'description', 'type', 'rating']
        }),
        ('Локація', {
            'fields': ['location'],
            'classes': ['collapse']
        }),
        ('Фото', {
            'fields': ['image'],
            'classes': ['wide']
        }),
        ('Системна інформація', {
            'fields': ['user'],
            'classes': ['collapse']
        })
    ]

admin.site.register(Place, PlaceAdmin)