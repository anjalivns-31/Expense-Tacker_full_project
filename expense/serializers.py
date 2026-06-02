from rest_framework import serializers  
from .models import Expense, Categories, RecurringExpense 


class CategorieySerializer(serializers.ModelSerializer):
    class Meta:
        model=Categories 
        fields="__all__"
        read_only_fields=["user"]

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model=Expense
        fields="__all__"
        read_only_fields=["user","is_deleted"]


class RecurringExpenseSErializer(serializers.ModelSerializer):
    class Meta:
        model=RecurringExpense
        fields="__all__"
        read_only_fields=["user"]

        