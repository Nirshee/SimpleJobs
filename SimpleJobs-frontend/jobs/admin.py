from django.contrib import admin
from .models import SavedSearch

@admin.register(SavedSearch)
class SavedSearchAdmin(admin.ModelAdmin):
    list_display = ('name', 'search_term', 'location', 'company_name', 'remote_only', 'created_at')
    list_filter = ('remote_only', 'created_at')
    search_fields = ('name', 'search_term', 'company_name')
    readonly_fields = ('created_at',)