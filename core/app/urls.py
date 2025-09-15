# myproject/urls.py
from django.contrib import admin
from django.urls import path
from .views import HomeView, SignupView, LoginView
from rest_framework_simplejwt.views import (
    TokenRefreshView,
    TokenVerifyView
)

urlpatterns = [

    # Auth
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),

    # JWT
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('token/verify/', TokenVerifyView.as_view(), name='token_verify'),

    # Protected home route
    path('home/', HomeView.as_view(), name='home'),
]
