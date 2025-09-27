from django.urls import path
from . import views

urlpatterns = [
    path('prompt/', views.RequestView.as_view(), name='request'),
]