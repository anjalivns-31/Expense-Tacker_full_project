from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import  Expense, RecurringExpense,Categories
from .serializers import CategorieySerializer,ExpenseSerializer,RecurringExpenseSErializer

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