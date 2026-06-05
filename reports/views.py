from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response 
from django.db.models import Sum
from expense.models import Expense
from income.models import Income
from django.utils import timezone
from rest_framework.permissions import IsAuthenticated
from datetime import timedelta

class MonthlyReportView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        today = timezone.now().date()
        income = Income.objects.filter(user=request.user,income_date__year=today.year,income_date__month=today.month).aggregate(total=Sum("amount"))
        total_income = income["total"] or 0
        expense = Expense.objects.filter(user=request.user,expense_date__year=today.year,expense_date__month=today.month).aggregate(total=Sum("amount"))
        total_expense = expense["total"] or 0
        return Response({"month": today.strftime("%B"),"income": total_income,"expense": total_expense,"saving": total_income - total_expense})
    

class WeeklyReportView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        today=timezone.now().date()
        week_start=today-timedelta(days=7)
        income=Income.objects.filter(user=request.user,income_date__range=[week_start,today]).aggregate(total=Sum("amount"))
        expense=Expense.objects.filter(user=request.user,expense_date__range=[week_start,today]).aggregate(total=Sum("amount"))
        total_income=income["total"] or 0
        total_expense=expense["total"] or 0
        return Response({"income":total_income,"expense":total_expense,"saving":total_income-total_expense})
    
class CategoryAnalysisView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        expense=Expense.objects.filter(user=request.user).aggregate(total=Sum("amount"))
        total_expense=expense["total"] or 0
        categories=Expense.objects.filter(user=request.user).values("categories__name").annotate(amount=Sum("amount"))
        result=[]
        for item in categories:
            percentage=(item["amount"]/total_expense*100) if total_expense else 0
            result.append({"category":item["categories__name"],"amount":item["amount"],"percentage":round(percentage,2)})
        return Response(result)
    

class DailyAverageView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        expense=Expense.objects.filter(user=request.user).aggregate(total=Sum("amount"))
        total_expense=expense["total"] or 0
        daily_avg=total_expense/30
        weekly_avg=total_expense/4
        monthly_avg=total_expense
        return Response({"daily_average": round(daily_avg, 2),"weekly_average": round(weekly_avg, 2),"monthly_average": round(monthly_avg, 2)})

class MostSpentCategoryView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        expense=Expense.objects.filter(user=request.user).values("categories__name").annotate(total=Sum("amount")).order_by("-total")[:5]
        return Response(expense)
    
class SavingTrackingCategoryView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        today=timezone.now().date()
        income=Income.objects.filter(user=request.user,income_date__year=today.year,income_date__month=today.month).aggregate(total=Sum("amount"))
        total_income=income["total"] or 0
        expense=Expense.objects.filter(user=request.user,expense_date__year=today.year,expense_date__month=today.month).aggregate(total=Sum("amount"))
        total_expense=expense["total"] or 0
        return Response({"Income":total_income,"Expense":total_expense,"Saving":total_income-total_expense})
    
        


