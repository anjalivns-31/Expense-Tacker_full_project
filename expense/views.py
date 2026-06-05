from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import  Expense, RecurringExpense,Categories
from .serializers import CategorieySerializer,ExpenseSerializer,RecurringExpenseSErializer
from rest_framework.views import APIView
from rest_framework.response import Response

class CategoryListCreateView( generics.ListCreateAPIView):
    serializer_class = CategorieySerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Categories.objects.filter( user=self.request.user ) | Categories.objects.filter( is_custom=False )
    def perform_create(self, serializer):
        serializer.save( user=self.request.user, is_custom=True)

    
class ExpenseListCreateView(generics.ListCreateAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Expense.objects.filter( user=self.request.user, is_deleted=False)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ExpenseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user, is_deleted=False)
    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()


class RecurringExpenseListCreateView(generics.ListCreateAPIView):
    serializer_class = RecurringExpenseSErializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return RecurringExpense.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class RecurringExpenseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = RecurringExpenseSErializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return RecurringExpense.objects.filter( user=self.request.user)
    


class ExpenseFilterView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        expenses = Expense.objects.filter(user=request.user,is_deleted=False)
        # Search
        search = request.GET.get("search")
        if search:
            expenses = expenses.filter(description__icontains=search)
        # Category
        category = request.GET.get("category")
        if category:
            expenses = expenses.filter(categories__name__icontains=category)
        # Multiple Categories
        categories = request.GET.getlist("categories")
        if categories:
            expenses = expenses.filter(categories__id__in=categories)
        # Date Range
        start_date = request.GET.get("start_date")
        end_date = request.GET.get("end_date")
        if start_date and end_date:
            expenses = expenses.filter(expense_date__range=[start_date, end_date])
        # Amount Range
        min_amount = request.GET.get("min_amount")
        max_amount = request.GET.get("max_amount")
        if min_amount:
            expenses = expenses.filter(amount__gte=min_amount)
        if max_amount:
            expenses = expenses.filter(amount__lte=max_amount)
        # Payment Method
        payment_mode = request.GET.get("payment_mode")
        if payment_mode:
            expenses = expenses.filter(payment_mode=payment_mode)
        serializer = ExpenseSerializer(expenses, many=True)
        return Response(serializer.data)