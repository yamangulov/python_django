"""
Маршруты приложения blogapp.

Определяют URL-адреса для работы с блогом,
в том числе страницу со списком статей.
"""

from django.urls import path

from .views import ArticlesListView

app_name = "blogapp"

urlpatterns = [
    path(
        "",
        ArticlesListView.as_view(),
        name="article-list",
    ),
]
