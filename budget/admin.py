from django.contrib import admin
from .models import Budget


@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ["id","user","category","budget_type","amount","start_date","end_date","created_at",]
    list_filter = ["budget_type","category",]
    ordering = ["-created_at"]