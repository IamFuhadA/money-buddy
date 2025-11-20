from django.contrib import admin
from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    """
    Admin interface for Transaction model.
    
    Provides list display, filtering, search, and date hierarchy
    for efficient transaction management.
    """
    
    list_display = ("title", "amount", "type", "date")
    list_filter = ("type", "date")
    search_fields = ("title", "notes")
    date_hierarchy = "date"
