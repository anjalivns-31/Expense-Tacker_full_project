from rest_framework import serializers
from .models import Budget,Categories


class BudgetSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source="user.username",read_only=True)
    category = serializers.SlugRelatedField(slug_field="name",queryset=Categories.objects.all(),required=False,allow_null=True)
    class Meta:
        model = Budget
        fields = "__all__"
        read_only_fields = ["user"]