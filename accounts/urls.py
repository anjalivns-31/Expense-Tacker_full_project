
from django.urls import path,include
from .views import RegisterView,ProfileView,ChangePasswordView
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [
    path("register/",RegisterView.as_view()),
    path("login/",TokenObtainPairView.as_view()),
    path("refresh/",TokenRefreshView.as_view()),
    path("profile/",ProfileView.as_view()),
    path("changepass/",ChangePasswordView.as_view()),
]