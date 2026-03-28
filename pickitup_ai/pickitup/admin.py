from django.contrib import admin
from .models import Issue

@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('id', 'issue_type', 'location', 'status', 'created_at')
    list_filter = ('status', 'issue_type')