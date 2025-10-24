from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Product, Order


def shop_index(request: HttpRequest) -> HttpResponse:
    """Главная страница магазина со списком доступных страниц"""
    context = {
        'pages': [
            {'name': 'Список продуктов', 'url': '/shop/products/'},
            {'name': 'Список заказов', 'url': '/shop/orders/'},
        ]
    }
    return render(request, 'shopapp/shop_index.html', context)


def products_list(request: HttpRequest) -> HttpResponse:
    """Список всех продуктов"""
    products = Product.objects.filter(archived=False).order_by('name')
    context = {
        'products': products,
    }
    return render(request, 'shopapp/products_list.html', context)


def orders_list(request: HttpRequest) -> HttpResponse:
    """Список всех заказов с загруженными пользователями и продуктами"""
    orders = Order.objects.select_related('user').prefetch_related('products').all()
    context = {
        'orders': orders,
    }
    return render(request, 'shopapp/orders_list.html', context)
