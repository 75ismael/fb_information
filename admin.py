from django.contrib import admin
from .models import Information


@admin.register(Information)
class InformationAdmin(admin.ModelAdmin):
    list_display = ('titre', 'content', 'source_url', 'category', 'create_at', 'published')
    list_filter = ('category', 'published')
    search_fields = ('titre', 'content')
    ordering = ('-create_at',)

