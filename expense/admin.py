from django.contrib import admin
from .models import Categories, Expense, RecurringExpense

# 

@admin.register(Categories)
class CategoriesAdmin(admin.ModelAdmin):
    list_display = ('id', 'get_username', 'name', 'created_at','is_custom')
    def get_username(self, obj):
        return obj.user.username
    get_username.short_description = "User"

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = [ 'id', 'user', 'categories', 'amount', 'description', 'notes', 'payment_mode', 'expense_date', 'is_deleted']

@admin.register(RecurringExpense)
class RecurringExpenseAdmin(admin.ModelAdmin):
    list_display = [ 'id', 'user', 'categories', 'amount', 'description', 'payment_mode', 'frequency', 'next_due_date','is_active']
