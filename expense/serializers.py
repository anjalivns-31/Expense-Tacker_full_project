from rest_framework import serializers  
from .models import Expense, Categories, RecurringExpense 


class CategorieySerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username', read_only=True)
    class Meta:
        model=Categories 
        fields="__all__"
        read_only_fields=["user"]

class ExpenseSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username', read_only=True)
    categories = serializers.SlugRelatedField(slug_field='name',queryset=Categories.objects.all())
    class Meta:
        model=Expense
        fields="__all__"
        read_only_fields=["user","is_deleted"]


class RecurringExpenseSErializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.username', read_only=True)
    categories = serializers.SlugRelatedField(slug_field='name',queryset=Categories.objects.all())
    class Meta:
        model=RecurringExpense
        fields="__all__"
        read_only_fields=["user"]

        