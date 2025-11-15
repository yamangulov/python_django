from timeit import default_timer

from django.http import HttpResponse, HttpRequest, HttpResponseRedirect, JsonResponse
from django.shortcuts import render, reverse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.decorators import user_passes_test
from django.utils.decorators import method_decorator

from .models import Product, Order


class ShopIndexView(View):
    """
    Представление главной страницы магазина.
    Отображает список тестовых продуктов и время работы сервера.
    """

    def get(self, request: HttpRequest) -> HttpResponse:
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


class ProductDetailsView(DetailView):
    """
    Детальное представление продукта.
    Использует шаблон shopapp/products-details.html
    """
    template_name = "shopapp/products-details.html"
    model = Product
    context_object_name = "product"


class ProductsListView(ListView):
    """
    Список продуктов, доступных (не архивных).
    """
    template_name = "shopapp/products-list.html"
    context_object_name = "products"
    queryset = Product.objects.filter(archived=False)


class ProductCreateView(CreateView):
    """
    Создание нового продукта.
    """
    model = Product
    fields = "name", "price", "description", "discount"
    success_url = reverse_lazy("shopapp:products_list")


class ProductUpdateView(UpdateView):
    """
    Обновление продукта.
    """
    model = Product
    fields = "name", "price", "description", "discount"
    template_name_suffix = "_update_form"

    def get_success_url(self):
        return reverse(
            "shopapp:product_details",
            kwargs={"pk": self.object.pk},
        )


class ProductDeleteView(DeleteView):
    """
    Архивация продукта (удаление не происходит, меняется поле archived).
    """
    model = Product
    success_url = reverse_lazy("shopapp:products_list")

    def form_valid(self, form):
        success_url = self.get_success_url()
        self.object.archived = True
        self.object.save()
        return HttpResponseRedirect(success_url)


class OrdersListView(LoginRequiredMixin, ListView):
    """
    Список всех заказов с предзагрузкой пользователя и продуктов.
    """
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )


class OrderDetailView(PermissionRequiredMixin, DetailView):
    """
    Детальное представление заказа.
    Доступ ограничен разрешением shopapp.view_order.
    Предзагрузка связанных моделей пользователя и продуктов.
    """
    permission_required = "shopapp.view_order"
    queryset = (
        Order.objects
        .select_related("user")
        .prefetch_related("products")
    )


class OrdersExportView(View):
    """
    Представление (view) для экспорта заказов (Order) в формате JSON.
    Доступ разрешён только администраторам (is_staff).
    В JSON по ключу 'orders' — список словарей с данными по каждому заказу:
        - id (ID заказа)
        - delivery_address (адрес доставки)
        - promocode (промокод)
        - user_id (ID пользователя)
        - products (список ID всех продуктов из заказа)
    """

    @method_decorator(user_passes_test(lambda u: u.is_staff))
    def get(self, request):
        orders = (
            Order.objects
            .select_related("user")
            .prefetch_related("products")
            .all()
        )
        orders_data = []
        for order in orders:
            orders_data.append({
                "id": order.pk,
                "delivery_address": order.delivery_address,
                "promocode": order.promocode,
                "user_id": order.user_id,
                "products": list(order.products.values_list("pk", flat=True)),
            })
        return JsonResponse({"orders": orders_data})
