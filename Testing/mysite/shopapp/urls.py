"""
Модуль маршрутизации (urls) приложения shopapp.

Этот файл содержит все URL-пути для основного функционала интернет-магазина:
- Главная страница магазина
- CRUD операции для продуктов (продукты создаются, обновляются, архивируются)
- Просмотр списка и деталей заказов
- Экспорт заказов в JSON (только для администраторов)

Каждый путь связывает URL с конкретным view-классом, обеспечивающим необходимую бизнес-логику.
Используются имена namespace "shopapp" для удобного обращения к маршрутам в шаблонах и тестах.
"""

from django.urls import path

from .views import (
    ShopIndexView,
    ProductDetailsView,
    ProductsListView,
    OrdersListView,
    OrderDetailView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    OrdersExportView,
)

app_name = "shopapp"

urlpatterns = [
    path("", ShopIndexView.as_view(), name="index"),
    path("products/", ProductsListView.as_view(), name="products_list"),
    path("products/create/", ProductCreateView.as_view(), name="product_create"),
    path("products/<int:pk>/", ProductDetailsView.as_view(), name="product_details"),
    path("products/<int:pk>/update/", ProductUpdateView.as_view(), name="product_update"),
    path("products/<int:pk>/archive/", ProductDeleteView.as_view(), name="product_delete"),
    path("orders/", OrdersListView.as_view(), name="orders_list"),
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order_details"),
    path("orders/export/", OrdersExportView.as_view(), name="orders_export"),
]
