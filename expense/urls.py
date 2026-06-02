from django.urls import path
from .views import *

urlpatterns = [

    path(
        "categories/",
        CategoryListCreateView.as_view()
    ),

    path(
        "expenses/",
        ExpenseListCreateView.as_view()
    ),

    path(
        "expenses/<int:pk>/",
        ExpenseDetailView.as_view()
    ),

    path(
        "recurring/",
        RecurringExpenseListCreateView.as_view()
    ),

    path(
        "recurring/<int:pk>/",
        RecurringExpenseDetailView.as_view()
    ),
]