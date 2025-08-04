from django.contrib import admin
from .models import CompanyKnowledge

@admin.register(CompanyKnowledge)
class CompanyKnowledgeAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at", "updated_at")
    search_fields = ("title", "content")
    ordering = ("-updated_at",)
