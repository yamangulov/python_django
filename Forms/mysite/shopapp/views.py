from timeit import default_timer

from django.contrib.auth.models import Group, User
from django.http import HttpResponse, HttpRequest
from django.shortcuts import render, redirect

from .models import Product, Order
from .forms import ProductModelForm, OrderModelForm


def shop_index(request: HttpRequest):
    products = [
        ('Laptop', 1999),
        ('Desktop', 2999),
        ('Smartphone', 999),
    ]
    context = {
        "time_running": default_timer(),
        "products": products,
    }
    return render(request, 'shopapp/shop-index.html', context=context)


def groups_list(request: HttpRequest):
    context = {
        "groups": Group.objects.prefetch_related('permissions').all(),
    }
    return render(request, 'shopapp/groups-list.html', context=context)


def products_list(request: HttpRequest):
    context = {
        "products": Product.objects.all(),
    }
    return render(request, 'shopapp/products-list.html', context=context)


def orders_list(request: HttpRequest):
    context = {
        "orders": Order.objects.select_related("user").prefetch_related("products").all(),
    }
    return render(request, 'shopapp/orders-list.html', context=context)

def create_product(request):
    if request.method == "POST":
        form = ProductModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("shopapp:products_list")  # Замените на имя вашего URL для списка продуктов
    else:
        form = ProductModelForm()
    return render(request, "shopapp/create-product.html", {"form": form})

def create_order(request):
    if request.method == "POST":
        form = OrderModelForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            else:
                # Здесь указываем пользователя-гостя, только для теста в учебном проекте
                guest_user = User.objects.get(username="guestuser")
                order.user = guest_user
            order.save()
            form.save_m2m()
            return redirect("shopapp:orders_list")
    else:
        form = OrderModelForm()
    return render(request, "shopapp/create-order.html", {"form": form})
