from django.urls import path,include
from . import views

urlpatterns = [
    path("", views.search_vulnerable, name='vulnerable'),
    path('secure/', views.search_secure, name='secure'),
]