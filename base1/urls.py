from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.base1, name="home"),
]
