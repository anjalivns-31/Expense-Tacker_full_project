from django.shortcuts import render
from .serializers import IncomeCategorySerializer,IncomeSourceSerializer,IncomeSerializer,RecurringIncomeSerializer
from .models import IncomeCategory, IncomeSource,Income, RecurringIncome
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from expense.models import Expense,RecurringExpense
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum

class IncomeCategoryListCreateView(generics.ListCreateAPIView):
    serializer_class=IncomeCategorySerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self):
        return IncomeCategory.objects.filter(user=self.request.user)
    def perform_create(self,serializer):
        serializer.save(user=self.request.user)

class IncomeSourceListCreateView(generics.ListCreateAPIView):
    serializer_class=IncomeSourceSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self):
        return IncomeSource.objects.filter(user=self.request.user)
    def perform_create(self,serializer):
        serializer.save(user=self.request.user)


class IncomeListCreateView(generics.ListCreateAPIView):
    serializer_class=IncomeSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class IncomeRetriveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    serializer_class=IncomeSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)

class RecurringIncomeListCreateAPIView(generics.ListCreateAPIView):
    serializer_class=RecurringIncomeSerializer
    permission_classes=[IsAuthenticated]
    def get_queryset(self):
        return RecurringIncome.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class IncomeVsExpenseView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        income = Income.objects.filter(user=request.user).aggregate(total=Sum("amount"))
        income_total = income["total"] or 0
        recurring_income = RecurringIncome.objects.filter(user=request.user).aggregate(total=Sum("amount"))
        recurring_income_total = recurring_income["total"] or 0
        expense = Expense.objects.filter(user=request.user).aggregate(total=Sum("amount"))
        expense_total = expense["total"] or 0
        recurring_expense = RecurringExpense.objects.filter(user=request.user).aggregate(total=Sum("amount"))
        recurring_expense_total = recurring_expense["total"] or 0
        total_income = income_total + recurring_income_total
        total_expense = expense_total + recurring_expense_total
        return Response({"total_income": total_income,"total_expense": total_expense,"balance": total_income - total_expense})