"""
shopapp.views
------------
View-функции и классы для отображения информации о продуктах и заказах.
"""

from timeit import default_timer

from django.contrib.auth.models import Group, User
from django.http import HttpResponse, HttpRequest
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView, View
)
from django import forms

from .models import Product, Order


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


class ProductListView(ListView):
    """
    Представление списка неархивированных продуктов, используя class-based view.
    """
    model = Product
    template_name = "shopapp/products-list.html"
    context_object_name = "products"

    def get_queryset(self):
        """Возвращает только неархивированные продукты."""
        return Product.objects.filter(archived=False)


class ProductDetailView(DetailView):
    """
    Представление деталей отдельного продукта.
    """
    model = Product
    template_name = "shopapp/product-detail.html"
    context_object_name = "product"


class ProductForm(forms.ModelForm):
    """
    Форма создания и редактирования продукта.
    """
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'discount']


class ProductCreateView(CreateView):
    """
    Представление создания нового продукта при помощи generic CreateView.
    """
    model = Product
    form_class = ProductForm
    template_name = "shopapp/product_form.html"
    success_url = reverse_lazy('shopapp:products_list')


class ProductUpdateView(UpdateView):
    """
    Представление обновления существующего продукта.
    """
    model = Product
    form_class = ProductForm
    template_name = "shopapp/product_form.html"
    success_url = reverse_lazy('shopapp:products_list')


class ProductArchiveView(View):
    """
    Представление для выполнения архивации (soft delete) продукта.
    GET - выводит предупреждение.
    POST - отмечает продукт как архивированный.
    """
    template_name = "shopapp/product_confirm_archive.html"

    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        return render(request, self.template_name, {"product": product})

    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.archived = True
        product.save()
        return redirect('shopapp:products_list')


class OrderListView(ListView):
    """
    Представление списка заказов с пользователем и продуктами.
    """
    model = Order
    template_name = "shopapp/orders-list.html"
    context_object_name = "orders"

    def get_queryset(self):
        return Order.objects.select_related("user").prefetch_related("products").all()


class OrderDetailView(DetailView):
    """
    Представление деталей отдельного заказа.
    """
    model = Order
    template_name = "shopapp/order-detail.html"
    context_object_name = "order"


class OrderForm(forms.ModelForm):
    """
    Форма создания и редактирования заказа с выбором пользователя и продуктов.
    """
    products = forms.ModelMultipleChoiceField(
        queryset=Product.objects.filter(archived=False),
        widget=forms.CheckboxSelectMultiple,
        required=True,
    )
    user = forms.ModelChoiceField(queryset=User.objects.all(), required=True)

    class Meta:
        model = Order
        fields = ['user', 'products', 'delivery_address', 'promocode']


class OrderCreateView(CreateView):
    """
    Представление создания нового заказа.
    """
    model = Order
    form_class = OrderForm
    template_name = "shopapp/order_form.html"
    success_url = reverse_lazy('shopapp:orders_list')


class OrderUpdateView(UpdateView):
    """
    Представление обновления существующего заказа.
    """
    model = Order
    form_class = OrderForm
    template_name = "shopapp/order_form.html"
    success_url = reverse_lazy('shopapp:orders_list')


class OrderDeleteView(DeleteView):
    """
    Представление удаления заказа с подтверждением.
    """
    model = Order
    template_name = "shopapp/order_confirm_delete.html"
    success_url = reverse_lazy('shopapp:orders_list')
