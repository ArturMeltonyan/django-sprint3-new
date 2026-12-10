"""Настройка маршрутов URL приложения статических страниц."""

from . import views
from django.urls import path

app_name = 'pages'

urlpatterns = [
    path('about/', views.about, name='about'),
    path('rules/', views.rules, name='rules'),
]
