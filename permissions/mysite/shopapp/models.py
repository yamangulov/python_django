"""
Модели приложения shopapp.

Определяет базовые сущности интернет-магазина:
Product (товар) и Order (заказ).
Добавлено поле created_by: связь продукта с пользователем-автором.
"""

from django.contrib.auth.models import User
from django.db import models

class Product(models.Model):
    """
    Модель продукта/товара магазина.

    Добавлено поле created_by - связь с пользователем (автором продукта).
    Один пользователь может создавать много продуктов,
    но каждый продукт связан только с одним пользователем.
    """
    name = models.CharField(max_length=100)
    description = models.TextField(null=False, blank=True)
    price = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    discount = models.SmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    archived = models.BooleanField(default=False)
    created_by = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="Создатель",
        help_text="Пользователь, создавший этот продукт",
        null=False,
        blank=False,
    )

    class Meta:
        ordering = ["name", "price"]

    def __str__(self):
        return f"Product(pk={self.pk}, name={self.name!r}, created_by={self.created_by.username!r})"


class Order(models.Model):
    """
    Модель заказа.

    Заказ содержит множество продуктов и привязан к пользователю.
    """
    delivery_address = models.TextField(null=True, blank=True)
    promocode = models.CharField(max_length=20, null=False, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    products = models.ManyToManyField(Product, related_name="orders")

    def __str__(self):
        return f"Order(pk={self.pk}, user={self.user.username!r})"
