from django.urls import path
from .views import UserAPIView, UserLoginAPIView

urlpatterns = [
    path("user/", UserAPIView.as_view(), name="User Api View"),
    path("login/", UserLoginAPIView.as_view(), name="User Login View"),
]
