from django.http import HttpResponse, HttpRequest
from django.shortcuts import render
from django.utils import timezone


def shop_index(request: HttpRequest) -> HttpResponse:
    products = [
        {"name": "Шоколадный торт", "price": 450.75},
        {"name": "Ванильное печенье", "price": 120.50},
        {"name": "Каппучино", "price": 150.00}
    ]
    context = {
        "time_running": timezone.now(),
        "products": products
    }
    return render(request, 'shopapp/shop-index.html', context=context)
