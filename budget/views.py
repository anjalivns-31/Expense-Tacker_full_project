from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Budget
from .serializers import BudgetSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum 
from expense.models import Expense


class BudgetListCreateView(generics.ListCreateAPIView):
    serializer_class = BudgetSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Budget.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class BudgetDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BudgetSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Budget.objects.filter(user=self.request.user)


class BudgetHistoryView(generics.ListAPIView):
    serializer_class = BudgetSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Budget.objects.filter(user=self.request.user).order_by("-created_at") 


class BudgetTrackingView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk):
        budget = Budget.objects.get(id=pk,user=request.user)
        spent = Expense.objects.filter(user=request.user,categories=budget.category,expense_date__range=[budget.start_date,budget.end_date]).aggregate(total=Sum("amount"))
        total_spent=spent["total"] or 0
        remaining = budget.amount - total_spent
        return Response({"budget": budget.amount,"spent": total_spent,"remaining": remaining})


class OverallBudgetTrackingView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        budget = Budget.objects.filter(user=request.user).aggregate(total=Sum("amount"))
        total_budget = budget["total"] or 0
        spent = Expense.objects.filter(user=request.user).aggregate(total=Sum("amount"))
        total_spent = spent["total"] or 0
        remaining = total_budget - total_spent
        return Response({"budget": total_budget,"spent": total_spent,"remaining": remaining})

