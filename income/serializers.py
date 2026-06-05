from .models import IncomeCategory,IncomeSource,Income,RecurringIncome
from rest_framework import serializers 

class IncomeCategorySerializer(serializers.ModelSerializer):
    user=serializers.CharField(source='user.username',read_only=True)
    class Meta:
        model=IncomeCategory
        fields="__all__"

class IncomeSourceSerializer(serializers.ModelSerializer):
    user=serializers.CharField(source='user.username',read_only=True)
    class Meta:
        model=IncomeSource
        fields="__all__"

class IncomeSerializer(serializers.ModelSerializer):
    user=serializers.CharField(source='user.username',read_only=True)
    source=serializers.SlugRelatedField(slug_field="name",queryset=IncomeSource.objects.all())
    category=serializers.SlugRelatedField(slug_field="name",queryset=IncomeCategory.objects.all())
    class Meta:
        model=Income
        fields="__all__"


class RecurringIncomeSerializer(serializers.ModelSerializer):
    user=serializers.CharField(source='user.username',read_only=True)
    source=serializers.SlugRelatedField(slug_field="name",queryset=IncomeSource.objects.all())
    categories=serializers.SlugRelatedField(slug_field="name",queryset=IncomeCategory.objects.all())
    class Meta:
        model=RecurringIncome
        fields="__all__"


