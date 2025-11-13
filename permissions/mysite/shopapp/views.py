"""
Вьюхи приложения shopapp.

Описывает представления для просмотра, создания, редактирования и удаления продуктов и заказов.
Добавлено ограничение разрешений на создание и редактирование продукта.
"""

from django.http import HttpResponse, HttpRequest, HttpResponseRedirect
from django.shortcuts import render, reverse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import PermissionRequiredMixin, UserPassesTestMixin

from .models import Product, Order


class ShopIndexView(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        context = {}
        return render(request, 'shopapp/shop-index.html', context=context)


class ProductDetailsView(DetailView):
    template_name = "shopapp/products-details.html"
    model = Product
    context_object_name = "product"


class ProductsListView(ListView):
    template_name = "shopapp/products-list.html"
    context_object_name = "products"
    queryset = Product.objects.filter(archived=False)


class ProductCreateView(PermissionRequiredMixin, CreateView):
    """
    Представление для создания продукта.

    Доступ разрешён только пользователям с правом 'shopapp.add_product'.
    """
    model = Product
    fields = "name", "price", "description", "discount"
    success_url = reverse_lazy("shopapp:products_list")
    permission_required = "shopapp.add_product"
    raise_exception = True  # 403 если нет прав

    def form_valid(self, form):
        # При создании продукта указываем текущего пользователя как создателя
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class ProductUpdateView(UserPassesTestMixin, UpdateView):
    """
    Представление для изменения продукта.

    Редактирование доступно только суперпользователю,
    либо автору продукта с разрешением 'shopapp.change_product'.
    """
    model = Product
    fields = "name", "price", "description", "discount"
    template_name_suffix = "_update_form"

    def get_success_url(self):
        return reverse(
            "shopapp:product_details",
            kwargs={"pk": self.object.pk},
        )

    def test_func(self):
        # Проверка прав
        user = self.request.user
        product = self.get_object()
        if user.is_superuser:
            return True
        if user.has_perm("shopapp.change_product") and product.created_by == user:
            return True
        return False


class ProductDeleteView(DeleteView):
    model = Product
    success_url = reverse_lazy("shopapp:products_list")

    def form_valid(self, form):
        # Архивируем вместо удаления
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)


class OrdersListView(ListView):
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )


class OrderDetailView(DetailView):
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )
