from django.urls import path
from .views import *

urlpatterns = [
    path('category/',IncomeCategoryListCreateView.as_view()),
    path('source/',IncomeSourceListCreateView.as_view()),
    path('incomes/',IncomeListCreateView.as_view()),
    path("incomes/<int:pk>/", IncomeRetriveUpdateDestroy.as_view()),
    path('recurringincome/',RecurringIncomeListCreateAPIView.as_view()),
    path("income-vs-expense/",IncomeVsExpenseView.as_view()),
]