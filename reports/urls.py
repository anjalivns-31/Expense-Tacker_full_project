from django.urls import path
from .views import *

urlpatterns = [
    path("monthly/",MonthlyReportView.as_view()),
    path("weekly/",WeeklyReportView.as_view()),
    path("categort_anlysis/",CategoryAnalysisView.as_view()),
    path("daily_avg/",DailyAverageView.as_view()),
    path("most_spent_cat/",MostSpentCategoryView.as_view()),
    path("saving_track/",SavingTrackingCategoryView.as_view()),
]