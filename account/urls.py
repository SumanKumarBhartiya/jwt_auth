from django.urls import path
from .views import function_api, StudentAPIView

urlpatterns = [
    path('user/', function_api),
    path('student', StudentAPIView.as_view(), name="student Api View"),
]