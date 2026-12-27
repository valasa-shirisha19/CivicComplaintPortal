from django.contrib import admin

from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'citizen', 'category', 'status', 'created_at')
    list_editable = ('status',)
    list_filter = ('status', 'category')
    search_fields = ('title', 'location', 'description', 'citizen__username')
