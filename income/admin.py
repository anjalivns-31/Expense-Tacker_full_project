from django.contrib import admin
from .models import IncomeCategory,Income,IncomeSource,RecurringIncome


@admin.register(IncomeCategory)
class IncomeCategoryAdmin(admin.ModelAdmin):
    list_display=['id','name','user','created_at'] 
    search_fields=["name"]


@admin.register(IncomeSource)
class IncomeSourceAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "user", "created_at"]
    search_fields = ["name"]

@admin.register(Income)
class IncomeAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "user",
        "category",
        "source",
        "amount",
        "description",
        "income_date",
        "created_at"
    ]


@admin.register(RecurringIncome)
class RecurringIncomeAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "user",
        "categories",
        "source",
        "amount",
        "frequency",
        "description",
        "start_date",
        "next_due_date",
        "is_active"
    ]