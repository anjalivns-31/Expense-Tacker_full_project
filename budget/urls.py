from django.urls import path
from .views import BudgetListCreateView,BudgetDetailView,BudgetHistoryView,BudgetTrackingView,OverallBudgetTrackingView

urlpatterns = [
    path("budgets/",BudgetListCreateView.as_view()),
    path("budgets/<int:pk>/",BudgetDetailView.as_view()),
    path("history/",BudgetHistoryView.as_view()),
    path("track/<int:pk>/",BudgetTrackingView.as_view()),
    path("overall-track/",OverallBudgetTrackingView.as_view()),
]
